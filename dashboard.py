import sqlite3
import pandas as pd
import streamlit as st
import altair as alt

st.set_page_config(page_title="Mindspace", page_icon="🧠", layout="wide")
st.title("🧠 Mindspace: Wellbeing Dashboard")
st.caption("Synthetic data plus anonymized live check-ins")

conn = sqlite3.connect("mindspace.db")
daily = pd.read_sql("SELECT * FROM daily_summary", conn)
weekly = pd.read_sql("SELECT * FROM weekly_summary", conn)
clean = pd.read_sql("SELECT * FROM clean_checkins", conn)
conn.close()

# KPIs
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total check-ins", len(clean))
c2.metric("Active users", clean["user_id"].nunique())
c3.metric("Avg mood (1-5)", round(clean["mood_score"].mean(), 2))
c4.metric("Avg sleep (hrs)", round(clean["sleep_hours"].mean(), 1))

# Daily mood chart
daily["checkin_date"] = pd.to_datetime(daily["checkin_date"])
st.subheader("Daily average mood")
mood_chart = alt.Chart(daily).mark_line().encode(
    x=alt.X("checkin_date:T", title="Date"),
    y=alt.Y("avg_mood:Q", scale=alt.Scale(domain=[1, 5]), title="Avg mood"),
)
st.altair_chart(mood_chart, width="stretch")

left, right = st.columns(2)
with left:
    st.subheader("Low-mood check-ins per week")
    st.bar_chart(weekly.set_index("week")["low_mood_count"])
with right:
    st.subheader("Mood score distribution")
    st.bar_chart(clean["mood_score"].value_counts().sort_index())

st.subheader("Weekly summary")
st.dataframe(weekly, width="stretch")