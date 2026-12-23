"""Cleans the raw enquiries and loads them into SQLite."""
import sqlite3, pandas as pd
df = pd.read_csv("data/enquiries_raw.csv")
raw = len(df)
df = df.drop_duplicates()
df["source"] = df["source"].str.strip().str.lower().str.capitalize()
df["joined"] = df["joined"].str.lower().str.startswith("y").astype(int)
t0 = pd.to_datetime(df["enquiry_time"]); t1 = pd.to_datetime(df["first_contact_time"])
df["response_hours"] = ((t1 - t0).dt.total_seconds() / 3600).round(1)
df["response_band"] = pd.cut(df["response_hours"], [-1,1,6,24,10**6],
    labels=["1. Within 1h","2. 1-6h","3. 6-24h","4. Over 24h"]).astype(object).fillna("5. Never contacted")
df["enquiry_month"] = t0.dt.strftime("%Y-%m")
df.sort_values("enquiry_id").to_csv("data/enquiries_clean.csv", index=False)
with sqlite3.connect("admissions.db") as db:
    df.to_sql("enquiries", db, index=False, if_exists="replace")
    pd.read_csv("data/courses.csv").to_sql("courses", db, index=False, if_exists="replace")
print(f"{raw} raw rows, {raw-len(df)} duplicates removed, {len(df)} clean rows")
