import pandas as pd
import hashlib

df = pd.read_csv("raw_checkins.csv")
print("Raw rows:", len(df))

# 1. one check-in per user per day (keep the first, drop the repeats)
df = df.drop_duplicates(subset=["user_id", "checkin_date"], keep="first")

# 2. remove invalid mood scores (valid range 1-5)
df = df[df["mood_score"].between(1, 5)]

# 3. fill missing sleep hours with the median
df["sleep_hours"] = df["sleep_hours"].fillna(df["sleep_hours"].median())

# 4. anonymize user_id (one-way hash)
df["user_id"] = df["user_id"].apply(
    lambda x: hashlib.sha256(x.encode()).hexdigest()[:10]
)

# 5. drop free-text notes (private)
df = df.drop(columns=["note"])

df.to_csv("clean_checkins.csv", index=False)
print("Clean rows:", len(df))