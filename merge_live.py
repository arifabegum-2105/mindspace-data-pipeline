import sqlite3
import hashlib
import pandas as pd

conn = sqlite3.connect("mindspace.db")

try:
    live = pd.read_sql("SELECT * FROM live_checkins", conn)
except Exception:
    live = pd.DataFrame()

if live.empty:
    print("No live check-ins yet")
else:
    # anonymize nickname the same way as before, and drop the private note
    live["user_id"] = live["nickname"].str.strip().str.lower().apply(
        lambda x: hashlib.sha256(x.encode()).hexdigest()[:10]
    )
    live["shared_with_psychologist"] = False
    live = live[["user_id", "checkin_date", "mood_score",
                 "sleep_hours", "shared_with_psychologist"]]

    clean = pd.read_sql("SELECT * FROM clean_checkins", conn)
    merged = pd.concat([clean, live], ignore_index=True)

    # one check-in per user per day (keep the latest)
    merged = merged.drop_duplicates(subset=["user_id", "checkin_date"], keep="last")

    merged.to_sql("clean_checkins", conn, if_exists="replace", index=False)
    print("Merged live check-ins:", len(live))

conn.close()