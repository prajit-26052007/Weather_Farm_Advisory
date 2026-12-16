🌦️ AI-49 — Weather Report & Farm Advisory

An AI-powered weather analysis and agricultural advisory application built using Python, Streamlit, Pandas, and Groq API.

Analyze historical weather data, visualize temperature and rainfall patterns, identify extreme weather conditions, and generate AI-powered recommendations for irrigation, crop spraying, and outdoor farming activities.

🌐 Live Website

🚀 Visit AI-49 Weather Report & Farm Advisory

Live Application URL:
https://app-template-kit--44130343-nmazviradjwkcwyxcvxmnn.streamlit.app/

📌 Project Overview

AI-49 is a Streamlit-based mini-project designed to make historical weather information more useful for agricultural planning.

The application allows users to upload weather datasets, analyze weather conditions, visualize trends, and receive AI-generated farm-work advisories using the Groq API.

It focuses on three important agricultural activities:

💧 Irrigation Advisory: General irrigation guidance based on historical rainfall and temperature readings.
🌾 Crop Spraying Advisory: Weather-aware guidance for suitable and unsuitable spraying conditions.
☀️ Outdoor Work Advisory: Recommendations based on rainfall, temperature, humidity, and wind speed.

The application also supports regional language translation and CSV report downloads.

Note: This application analyzes historical weather data. It does not provide live weather forecasts or predict future weather conditions.

✨ Key Features
📂 1. Weather Data Management
Upload and preview weather_daily.csv.
Validate required columns and data formats.
Detect empty or invalid CSV files.
Select a location and custom date range.
Filter historical weather readings.
📊 2. Weather Analytics
Generate weekly weather summaries using Pandas.
Calculate average maximum and minimum temperatures.
Analyze rainfall, humidity, and wind speed.
Identify heavy-rain days (rain_mm > 64.5).
Identify extreme-heat days (temp_max_c > 40).
Display temperature and rainfall charts.
🤖 3. AI-Powered Farm Advisory
Generate irrigation recommendations.
Generate weather-aware crop spraying guidance.
Generate outdoor-work recommendations.
Use Groq API for structured AI responses.
Generate date-specific advisories using uploaded readings.
🌍 4. Regional Language Translation
Translate AI-generated recommendations.
Support a selected regional language.
Improve accessibility for farmers and other users.
🛡️ 5. AI Response Validation
Validate Groq JSON responses.
Ensure advisory dates match selected uploaded dates.
Reject missing dates.
Reject duplicate dates.
Reject dates outside the selected dataset.
Prevent unsupported future weather predictions.
📥 6. Download Reports
View generated advisory tables.
Download advisory results as CSV.
Use exported reports for further analysis and record-keeping.
🛠️ Technology Stack
Technology	Purpose
Python 3.10+	Core programming language
Streamlit	Web application framework
Pandas	Data processing and analysis
Plotly / Streamlit charts	Data visualization
Groq API	AI-powered recommendations
Llama 3.3 70B Versatile	Default AI model
python-dotenv	Environment variable management
Unittest	Automated testing
📁 Dataset Information

The project includes a synthetic demonstration dataset:

data/weather_daily.csv

Attribute	Details
Total records	240 synthetic rows
Locations	Coimbatore and Madurai
Start date	2025-01-01
End date	2025-04-30
File format	CSV
Data type	Synthetic weather data
Required CSV Columns
Column	Description
date	Weather observation date
location	Location name
temp_max_c	Maximum temperature in Celsius
temp_min_c	Minimum temperature in Celsius
rain_mm	Rainfall in millimeters
humidity_pct	Relative humidity percentage
wind_kmph	Wind speed in km/h

Important: The included dataset contains synthetic sample readings. It is intended for demonstration and testing, not as a real weather record or official forecast.

⚙️ Installation & Setup
1. Clone the Repository
bash
git clone <your-github-repository-url>
cd AI49_Weather_Farm_Advisory

2. Create a Virtual Environment

Windows:

bash
python -m venv .venv
.venv\Scripts\activate


macOS / Linux:

bash
python3 -m venv .venv
source .venv/bin/activate

3. Install Dependencies
bash
pip install -r requirements.txt

4. Configure Groq API Key

Create a .env file in the project root directory.

Add your API key:

env
GROQ_API_KEY=your_real_key_here


Get your API key from:

🔑 Groq Console – API Keys

Security: Never upload your .env file or expose your API key in a public GitHub repository.

5. Run the Application
bash
streamlit run app.py


The application will open in your default browser.

6. Upload the Dataset

Upload the sample dataset:

text
data/weather_daily.csv


Select your preferred location and date range to explore weather analytics and generate agricultural advisories.

☁️ Deployment – Streamlit Community Cloud

The project is deployed using Streamlit Community Cloud.

🌐 Live Application

Open AI-49 Weather Report & Farm Advisory

Deployment Steps
Push your project to a GitHub repository.
Visit Streamlit Community Cloud.
Connect your GitHub account.
Select your repository.
Choose app.py as the application entry point.
Open application settings and select Secrets.
Add your Groq API key:
toml
GROQ_API_KEY = "your_real_key_here"

Deploy the application.
Upload the sample CSV and verify that the application works correctly.
🔄 AI Processing Workflow

The application follows a structured workflow:

Data Upload: User uploads a historical weather CSV file.
Data Validation: Pandas checks required columns and validates the uploaded dataset.
Data Filtering: Weather readings are filtered by selected location and date range.
Weather Analysis: Weekly averages, rainfall totals, and extreme-weather flags are calculated.
AI Processing: Only selected weather dates and required columns are sent to Groq.
Advisory Generation: Groq generates structured JSON recommendations for each selected date.
Response Validation: The application checks missing, duplicate, and out-of-range dates.
Language Translation: The generated advisory is translated into the selected regional language.
Report Export: Users can download the final advisory table as CSV.
🧠 AI Model Configuration

Default Model: llama-3.3-70b-versatile

The model is configured in the application sidebar.

Users can select another currently supported Groq model if the default model becomes unavailable.

🧪 Testing

Automated tests are included to verify data validation functionality.

Run the test suite:

bash
python -m unittest discover -s tests -v


Refer to test-log.md for the test plan and recorded test outcomes.

📂 Project Structure
text
AI49_Weather_Farm_Advisory/
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── test-log.md
│
├── data/
│   └── weather_daily.csv
│
├── prompts/
│   └── farm_advisory_prompt.txt
│
└── tests/
    └── test_data_validation.py

🛡️ Responsible AI & Limitations
Uses historical weather readings, not live weather forecasts.
Does not predict future weather conditions.
AI-generated recommendations are general guidance, not guaranteed agricultural outcomes.
Spraying recommendations avoid naming specific chemicals.
Advisory dates are validated against uploaded weather records.
Synthetic demonstration data is provided by default.
Important agricultural decisions should be verified with local agricultural experts.
Do not upload personal, confidential, or sensitive information.
🎯 Project Objectives
Demonstrate the practical application of Generative AI in agriculture.
Convert historical weather datasets into meaningful insights.
Explore AI-assisted irrigation and farm-work planning.
Improve accessibility through regional language translation.
Demonstrate integration of Python, Pandas, Streamlit, and Groq API.
Build a simple, interactive agricultural decision-support application.
👨‍💻 Project Information
Field	Information
Project ID	AI-49
Project Name	Weather Report & Farm Advisory
Application Type	Streamlit Web Application
Programming Language	Python
AI Integration	Groq API
Default AI Model	Llama 3.3 70B Versatile
Deployment Platform	Streamlit Community Cloud
🌐 Live Application

Experience the project online:

🚀 Launch AI-49 Weather Report & Farm Advisory

⭐ If you find this project useful, consider giving the GitHub repository a star!

🌱 AI-powered insights for smarter agricultural planning.
