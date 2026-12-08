import random
import pandas as pd
from datetime import date, timedelta

random.seed(42)

NOTES = [
    "Felt calm today",
    "Too many thoughts at night",
    "Talked to a friend, felt lighter",
    "Tired and low",
    "Good day at college",
    "Felt anxious before class",
]

rows = []
start = date(2026, 11, 1)

for user in range(1, 51):                 # 50 fake users
    for day in range(30):                 # 30 days each
        if random.random() < 0.2:         # some users skip days
            continue
        rows.append({
            "user_id": f"U{user:03d}",
            "checkin_date": start + timedelta(days=day),
            "mood_score": random.randint(1, 5),
            "sleep_hours": round(random.uniform(3, 9), 1),
            "note": random.choice(NOTES),
            "shared_with_psychologist": random.choice([True, False]),
        })

df = pd.DataFrame(rows)
# add some messy rows to practise cleaning
dirty = df.sample(30, random_state=1).copy()
dirty.loc[dirty.index[:10], "mood_score"] = 9          # invalid score
dirty.loc[dirty.index[10:20], "sleep_hours"] = None    # missing value
df = pd.concat([df, dirty], ignore_index=True)         # last 30 are duplicates
df.to_csv("raw_checkins.csv", index=False)
print(df.head())
print("Rows:", len(df))