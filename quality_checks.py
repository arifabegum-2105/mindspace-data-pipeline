import sqlite3
import sys
import pandas as pd

conn = sqlite3.connect("mindspace.db")
df = pd.read_sql("SELECT * FROM clean_checkins", conn)
daily = pd.read_sql("SELECT * FROM daily_summary", conn)
conn.close()

checks = {
    "table is not empty": len(df) > 0,
    "no missing values": df.isnull().sum().sum() == 0,
    "mood_score between 1 and 5": df["mood_score"].between(1, 5).all(),
    "sleep_hours between 0 and 24": df["sleep_hours"].between(0, 24).all(),
    "no duplicate rows": not df.duplicated().any(),
    "user_ids are anonymized": not df["user_id"].str.startswith("U0").any(),
    "no free-text notes stored": "note" not in df.columns,
    "daily summary check-ins add up": daily["checkins"].sum() == len(df),
    "one check-in per user per day": not df.duplicated(subset=["user_id",      "checkin_date"]).any(),
}

failed = 0
for name, passed in checks.items():
    print(("PASS  " if passed else "FAIL  ") + name)
    if not passed:
        failed += 1

if failed:
    print(f"\n{failed} check(s) failed")
    sys.exit(1)
print("\nAll checks passed")