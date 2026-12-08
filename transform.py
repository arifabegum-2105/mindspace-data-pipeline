import sqlite3
import pandas as pd

conn = sqlite3.connect("mindspace.db")
df = pd.read_sql("SELECT * FROM clean_checkins", conn)
df["checkin_date"] = pd.to_datetime(df["checkin_date"])

# 1. Daily summary
daily = df.groupby("checkin_date").agg(
    avg_mood=("mood_score", "mean"),
    avg_sleep=("sleep_hours", "mean"),
    checkins=("user_id", "count"),
).round(2).reset_index()

# 2. Weekly summary
df["week"] = df["checkin_date"].dt.to_period("W").astype(str)
weekly = df.groupby("week").agg(
    avg_mood=("mood_score", "mean"),
    avg_sleep=("sleep_hours", "mean"),
    active_users=("user_id", "nunique"),
    low_mood_count=("mood_score", lambda s: (s <= 2).sum()),
).round(2).reset_index()

# save to database
daily["checkin_date"] = daily["checkin_date"].dt.strftime("%Y-%m-%d")
daily.to_sql("daily_summary", conn, if_exists="replace", index=False)
weekly.to_sql("weekly_summary", conn, if_exists="replace", index=False)

print(daily.head())
print(weekly)
conn.close()