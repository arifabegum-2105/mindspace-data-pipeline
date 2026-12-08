# Mindspace: Wellbeing Data Pipeline

An end-to-end data engineering project for a privacy-first mental wellbeing app.
Uses synthetic, anonymized data only. No real user data is involved.

## Pipeline
Generate → Clean & anonymize → Store (SQLite) → Transform → Quality checks → Dashboard

## What it does
- Generates synthetic daily mood check-ins (50 users, 30 days)
- Cleans data: removes duplicates, invalid scores, fills missing values
- Anonymizes user IDs (SHA-256) and drops private free-text notes
- Stores raw and clean layers in SQLite
- Builds daily and weekly summaries
- Runs 9 automated data quality checks
- Shows a Streamlit dashboard
- Scheduled daily with Windows Task Scheduler

## Run it
pip install -r requirements.txt
python run_pipeline.py
streamlit run dashboard.py

## Tech
Python, pandas, SQLite, Streamlit

## Future work
Psychologist matching, a "Get help now" safety page, and chat agents.