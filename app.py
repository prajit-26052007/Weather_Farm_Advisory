import json
import os
from datetime import date

import pandas as pd
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

REQUIRED_COLUMNS = [
    "date", "location", "temp_max_c", "temp_min_c",
    "rain_mm", "humidity_pct", "wind_kmph"
]
NUMERIC_COLUMNS = ["temp_max_c", "temp_min_c", "rain_mm", "humidity_pct", "wind_kmph"]
HEAVY_RAIN_MM = 64.5
HEAT_C = 40.0

st.set_page_config(page_title="Weather Report & Farm Advisory", page_icon="🌦️", layout="wide")
st.title("🌦️ Weather Report & Farm Advisory")
st.caption("Historical-data summary and farm-work guidance based only on the CSV you upload. This is not an official forecast.")

def load_and_validate_csv(uploaded_file):
    """Read and validate uploaded weather data. Returns (dataframe, error_message)."""
    try:
        data = pd.read_csv(uploaded_file)
    except Exception as exc:
        return None, f"Could not read the CSV: {exc}"
    if data.empty:
        return None, "The uploaded CSV is empty."
    missing = [col for col in REQUIRED_COLUMNS if col not in data.columns]
    if missing:
        return None, "Missing required columns: " + ", ".join(missing)
    data = data[REQUIRED_COLUMNS].copy()
    data["date"] = pd.to_datetime(data["date"], errors="coerce").dt.date
    if data["date"].isna().any():
        return None, "Some date values are invalid. Use YYYY-MM-DD format."
    if data["location"].isna().any() or (data["location"].astype(str).str.strip() == "").any():
        return None, "Location values cannot be empty."
    for col in NUMERIC_COLUMNS:
        data[col] = pd.to_numeric(data[col], errors="coerce")
        if data[col].isna().any():
            return None, f"Column '{col}' contains missing or non-numeric values."
    if (data["humidity_pct"] < 0).any() or (data["humidity_pct"] > 100).any():
        return None, "Humidity must be between 0 and 100 percent."
    if (data[["rain_mm", "wind_kmph"]] < 0).any().any():
        return None, "Rainfall and wind speed cannot be negative."
    return data.sort_values(["location", "date"]), None

def add_flags(data):
    result = data.copy()
    result["heavy_rain"] = result["rain_mm"] > HEAVY_RAIN_MM
    result["heat_day"] = result["temp_max_c"] > HEAT_C
    return result

def weekly_summary(data):
    """All counts, totals and averages are calculated with pandas."""
    if data.empty:
        return pd.DataFrame()
    work = data.copy()
    work["week_start"] = pd.to_datetime(work["date"]).dt.to_period("W-SUN").dt.start_time.dt.date
    return (work.groupby(["location", "week_start"], as_index=False)
            .agg(days=("date", "count"),
                 avg_max_temp_c=("temp_max_c", "mean"),
                 avg_min_temp_c=("temp_min_c", "mean"),
                 total_rain_mm=("rain_mm", "sum"),
                 avg_humidity_pct=("humidity_pct", "mean"),
                 heavy_rain_days=("heavy_rain", "sum"),
                 heat_days=("heat_day", "sum")))

def make_advisory_prompt(data, language):
    # Only selected rows and relevant columns are sent to the model.
    columns = ["date", "location", "temp_max_c", "temp_min_c", "rain_mm",
               "humidity_pct", "wind_kmph", "heavy_rain", "heat_day"]
    records = data[columns].to_dict(orient="records")
    return f"""
You are assisting with cautious farm-work planning from supplied historical readings.
Use ONLY the dates and values in the JSON data below. Do not predict future weather,
invent readings, or mention a date absent from the data. Return one advisory for each
provided date. Give practical, general guidance for irrigation, spraying, and outdoor work.
Do not name specific chemicals or pesticide products. If rainfall is high, mention checking
field moisture before irrigation. If rain or wind may affect spraying, advise postponing
spraying and following local agricultural guidance. Treat heat days cautiously.
Translate the advisory into: {language}.

Return ONLY valid JSON in this exact shape:
{{
  "advisories": [
    {{
      "date": "YYYY-MM-DD",
      "irrigation": "short advice",
      "spraying": "short advice",
      "outdoor_work": "short advice",
      "translated_advisory": "translation of the combined advice"
    }}
  ]
}}

DATA:
{json.dumps(records, ensure_ascii=False, default=str)}
"""

def get_groq_key():
    try:
        return st.secrets.get("GROQ_API_KEY", None)
    except Exception:
        return os.getenv("GROQ_API_KEY")

def generate_advisories(data, language, model_name):
    api_key = get_groq_key()
    if not api_key:
        raise RuntimeError("Groq API key not found. Add GROQ_API_KEY to .env or Streamlit Secrets.")
    client = Groq(api_key=api_key)
    prompt = make_advisory_prompt(data, language)
    response = client.chat.completions.create(
        model=model_name,
        messages=[
            {"role": "system", "content": "Follow the user's data-grounding and JSON-only instructions exactly."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2,
        response_format={"type": "json_object"},
    )
    content = response.choices[0].message.content
    parsed = json.loads(content)
    advisories = pd.DataFrame(parsed.get("advisories", []))
    required = {"date", "irrigation", "spraying", "outdoor_work", "translated_advisory"}
    if advisories.empty or not required.issubset(advisories.columns):
        raise ValueError("The AI response was empty or did not contain the required fields.")
    advisories["date"] = pd.to_datetime(advisories["date"], errors="coerce").dt.date
    valid_dates = set(data["date"])
    if advisories["date"].isna().any() or not set(advisories["date"]).issubset(valid_dates):
        raise ValueError("The AI returned a date outside the selected uploaded data. Please try again.")
    if advisories["date"].duplicated().any():
        raise ValueError("The AI returned duplicate advisory dates. Please try again.")
    # Ensure one advisory per uploaded date; do not silently accept omitted days.
    if set(advisories["date"]) != valid_dates:
        raise ValueError("The AI did not return an advisory for every selected date. Please try again.")
    return advisories.sort_values("date")

with st.sidebar:
    st.header("Settings")
    language = st.selectbox("Translate advisory into", ["Tamil", "Hindi", "Telugu", "Kannada", "Malayalam", "English"])
    model_name = st.text_input("Groq model", value="llama-3.3-70b-versatile")
    st.caption("Set GROQ_API_KEY in .env locally or in Streamlit Community Cloud → App settings → Secrets.")

uploaded = st.file_uploader("Upload weather_daily.csv", type=["csv"])
if uploaded:
    data, error = load_and_validate_csv(uploaded)
    if error:
        st.error(error)
        st.stop()
    if len(data) < 180:
        st.warning(f"The assignment recommends at least 180 rows. Your file has {len(data)} rows.")
    data = add_flags(data)

    st.subheader("Uploaded data preview")
    st.dataframe(data.head(20), use_container_width=True)

    locations = sorted(data["location"].astype(str).unique().tolist())
    chosen_location = st.selectbox("Choose location", locations)
    loc_data = data[data["location"].astype(str) == chosen_location].copy()
    min_date, max_date = min(loc_data["date"]), max(loc_data["date"])
    selected_range = st.date_input("Choose date range", value=(min_date, max_date),
                                   min_value=min_date, max_value=max_date)
    if isinstance(selected_range, tuple) and len(selected_range) == 2:
        start_date, end_date = selected_range
    else:
        start_date = end_date = selected_range
    selected = loc_data[(loc_data["date"] >= start_date) & (loc_data["date"] <= end_date)].copy()

    if selected.empty:
        st.warning("No readings are available in the selected date range.")
        st.stop()

    st.subheader(f"Historical weather report — {chosen_location}")
    st.info("Historical uploaded readings only. This application does not forecast future weather.")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Days", len(selected))
    c2.metric("Average max temperature", f"{selected['temp_max_c'].mean():.1f} °C")
    c3.metric("Total rainfall", f"{selected['rain_mm'].sum():.1f} mm")
    c4.metric("Heavy-rain / heat days", f"{int(selected['heavy_rain'].sum())} / {int(selected['heat_day'].sum())}")

    st.subheader("Weekly summary")
    summary = weekly_summary(selected)
    st.dataframe(summary.round(2), use_container_width=True)

    st.subheader("Weather charts")
    chart_data = selected.set_index(pd.to_datetime(selected["date"]))
    st.write("Maximum and minimum temperature (°C)")
    st.line_chart(chart_data[["temp_max_c", "temp_min_c"]])
    st.write("Rainfall (mm)")
    st.bar_chart(chart_data[["rain_mm"]])
    flagged = selected[selected["heavy_rain"] | selected["heat_day"]]
    st.subheader("Flagged days")
    if flagged.empty:
        st.success("No heavy-rain or heat days in this selected range.")
    else:
        st.dataframe(flagged[["date", "temp_max_c", "rain_mm", "heavy_rain", "heat_day"]], use_container_width=True)

    st.subheader("AI farm advisory")
    st.caption("AI advice is generated only for dates in the selected uploaded readings. Verify decisions with local agricultural experts.")
    if st.button("Generate day-wise advisories", type="primary"):
        if len(selected) > 45:
            st.warning("Select 45 days or fewer per request to keep the AI prompt focused.")
        else:
            with st.spinner("Generating advisories with Groq..."):
                try:
                    advice = generate_advisories(selected, language, model_name)
                    st.session_state["last_advice"] = advice
                    st.session_state["last_advice_location"] = chosen_location
                    st.success("Advisories generated and date-checked.")
                except Exception as exc:
                    st.error(f"Could not generate valid advisories: {exc}")
    if "last_advice" in st.session_state and st.session_state.get("last_advice_location") == chosen_location:
        st.dataframe(st.session_state["last_advice"], use_container_width=True)
        csv_bytes = st.session_state["last_advice"].to_csv(index=False).encode("utf-8")
        st.download_button("Download advisory CSV", csv_bytes, "farm_advisories.csv", "text/csv")
else:
    st.info("Upload a CSV with the required columns to begin. A sample dataset is included in the project ZIP.")
    st.markdown("**Required columns:** " + ", ".join(REQUIRED_COLUMNS))
