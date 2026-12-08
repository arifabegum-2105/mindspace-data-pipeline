import sqlite3
import pandas as pd

raw = pd.read_csv("raw_checkins.csv")
clean = pd.read_csv("clean_checkins.csv")

conn = sqlite3.connect("mindspace.db")

raw.to_sql("raw_checkins", conn, if_exists="replace", index=False)
clean.to_sql("clean_checkins", conn, if_exists="replace", index=False)

# quick check
print(pd.read_sql("SELECT COUNT(*) AS rows FROM raw_checkins", conn))
print(pd.read_sql("SELECT COUNT(*) AS rows FROM clean_checkins", conn))
print(pd.read_sql(
    "SELECT mood_score, COUNT(*) AS total FROM clean_checkins GROUP BY mood_score",
    conn))

conn.close()