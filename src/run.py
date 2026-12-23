import sqlite3, pandas as pd
db = sqlite3.connect("admissions.db")
for q in open("sql/analysis.sql").read().split(";"):
    if q.strip():
        print("\n" + q.strip().splitlines()[0]); print(pd.read_sql(q, db).to_string(index=False))
