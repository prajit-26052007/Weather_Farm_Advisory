# AI-49 — Weather Report & Farm Advisory

A Streamlit mini-project that summarizes uploaded historical weather readings and generates cautious, date-grounded farm-work advisories using the Groq API.

## Features
- Upload and preview `weather_daily.csv`.
- Validate required columns and report invalid/empty files.
- Select a location and date range.
- Calculate weekly summaries with Pandas.
- Flag heavy-rain days (`rain_mm > 64.5`) and heat days (`temp_max_c > 40`).
- Display temperature and rainfall charts.
- Generate irrigation, spraying, and outdoor-work advisories with Groq.
- Translate the advisory into a selected regional language.
- Check that AI advisory dates exactly match the selected uploaded dates.
- Download the advisory table as CSV.

## Dataset
`data/weather_daily.csv` contains 240 synthetic sample rows for Coimbatore and Madurai, dated 2025-01-01 through 2025-04-30. It is synthetic demonstration data, not a real weather record or official forecast. Replace it with a suitable public dataset if required.

Required columns:
`date, location, temp_max_c, temp_min_c, rain_mm, humidity_pct, wind_kmph`

## Setup (VS Code / terminal)
1. Install Python 3.10 or newer.
2. Extract the ZIP and open this folder in VS Code.
3. Create and activate a virtual environment:

   Windows:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

   macOS/Linux:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

4. Install packages:
   ```bash
   pip install -r requirements.txt
   ```
5. Copy `.env.example` to `.env` and add your Groq API key:
   ```env
   GROQ_API_KEY=your_real_key_here
   ```
   Never commit `.env` or share your API key.
6. Run:
   ```bash
   streamlit run app.py
   ```
7. Upload `data/weather_daily.csv` in the app.

The app automatically loads `GROQ_API_KEY` from a local `.env` file and also supports Streamlit Secrets.

## Streamlit Community Cloud
- Push the project to a GitHub repository (do not upload `.env`).
- Deploy the repository on Streamlit Community Cloud.
- In app settings → Secrets, add:
  ```toml
  GROQ_API_KEY = "your_real_key_here"
  ```
- Confirm the app runs with the sample CSV.

## AI workflow
1. Pandas validates and filters the uploaded CSV.
2. Pandas computes weekly averages, totals, and flag counts.
3. Only the selected date rows and the columns required for advice are sent to Groq.
4. Groq returns JSON with advice for each selected date.
5. The app validates the returned fields and rejects dates outside the selected uploaded range or missing/duplicate dates.

## Model
Default model configured in the sidebar: `llama-3.3-70b-versatile`. Availability may change; select a currently supported Groq model if needed.

## Responsible AI
- The interface labels the readings as historical data, not an official forecast.
- The model is instructed not to predict future weather.
- The app validates that every advisory date exists in the selected uploaded readings.
- Spraying advice avoids naming specific chemicals.
- Use public or synthetic data only; do not upload personal or confidential information.
- Treat advice as general guidance and verify important farm decisions with local agricultural experts.

## Testing
See `test-log.md` for the test plan and outcomes. Run automated validation tests with:
```bash
python -m unittest discover -s tests -v
```

## Project structure
```text
AI49_Weather_Farm_Advisory/
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── test-log.md
├── data/
│   └── weather_daily.csv
├── prompts/
│   └── farm_advisory_prompt.txt
└── tests/
    └── test_data_validation.py
```
