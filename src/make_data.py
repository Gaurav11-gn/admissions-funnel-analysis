"""Creates SIMULATED coaching-class enquiry data, with deliberate mess to clean."""
import numpy as np, pandas as pd
r = np.random.default_rng(42)
n = 2400
src = r.choice(["Instagram","Walk-in","Referral","Google","Pamphlet"], n, p=[.38,.17,.15,.20,.10])
course = r.choice(["C1","C2","C3","C4"], n, p=[.30,.30,.25,.15])
when = pd.Timestamp("2026-01-01") + pd.to_timedelta(r.integers(0,334,n),"D") + pd.to_timedelta(r.integers(9,23,n),"h")
base_delay = {"Instagram":20,"Walk-in":0.5,"Referral":4,"Google":10,"Pamphlet":8}
delay = np.round(np.array([r.exponential(base_delay[s]) for s in src]),1)
p = np.array([{"Instagram":.13,"Walk-in":.34,"Referral":.42,"Google":.22,"Pamphlet":.15}[s] for s in src])
p *= np.select([delay<=1, delay<=6, delay<=24], [1.3,1.1,.8], .5)
joined = r.random(n) < p
contacted = (r.random(n) > .06) | joined
def mess(s): return r.choice([s, s.lower(), s.upper(), s+" "], p=[.85,.06,.04,.05])
df = pd.DataFrame({
 "enquiry_id":[f"E{i:05d}" for i in range(1,n+1)],
 "enquiry_time":when.strftime("%Y-%m-%d %H:%M"),
 "source":[mess(s) for s in src],
 "course_id":course,
 "first_contact_time":[(w+pd.Timedelta(hours=float(d))).strftime("%Y-%m-%d %H:%M") if c else "" for w,d,c in zip(when,delay,contacted)],
 "joined":[r.choice(["Yes","yes","Y"]) if j else r.choice(["No","no","N"]) for j in joined]})
df = pd.concat([df, df.sample(45, random_state=1)]).sample(frac=1, random_state=2)
df.to_csv("data/enquiries_raw.csv", index=False)
pd.DataFrame({"course_id":["C1","C2","C3","C4"],"course_name":["Tally and GST","Spoken English","MS-CIT Basics","Python Programming"],
 "fee_inr":[8000,6000,4500,12000]}).to_csv("data/courses.csv", index=False)
