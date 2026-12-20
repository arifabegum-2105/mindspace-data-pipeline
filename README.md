# Mindspace: Wellbeing Data Pipeline

An end-to-end data engineering project for a privacy-first mental wellbeing app.
Built and tested with synthetic data. Live check-ins are anonymized before analysis.

![Dashboard](Dashboard.png)

## Pipeline
Generate / Collect → Clean & anonymize → Store (SQLite) → Merge live entries → Transform → Quality checks → Dashboard

## What it does
- Generates synthetic daily mood check-ins (50 users, 30 days)
- Live check-in form (Streamlit) saves entries to the database
- Cleans data: removes duplicates, invalid scores, fills missing values
- Anonymizes user IDs (SHA-256); private notes never reach the analytics layer
- Stores raw and clean layers in SQLite
- Builds daily and weekly summaries
- Runs 9 automated data quality checks
- Shows a Streamlit dashboard
- Scheduled daily with Windows Task Scheduler

## Run it
```
pip install -r requirements.txt
python run_pipeline.py
streamlit run dashboard.py
streamlit run checkin_app.py --server.port 8502
```

## Tech
Python, pandas, SQLite, Streamlit

## Future work
Psychologist matching, a "Get help now" safety page, and chat agents.
