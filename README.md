# Admissions Funnel Analysis: Where Is a Coaching Class Losing Enquiries?

> **Note:** The data is **simulated** (2,400 enquiries, Jan–Nov 2026). The patterns were
> built into the data generator, so the results demonstrate the method, not real business facts.

## Business question
Which enquiry sources and follow-up times are linked to admissions, and what should the class test?

## Tools
Python (pandas, NumPy), SQL (SQLite)

## Key findings
| Source | Enquiries | Admissions | Conversion |
|---|---|---|---|
| Referral | 331 | 156 | 47.1% |
| Walk-in | 417 | 175 | 42.0% |
| Google | 483 | 102 | 21.1% |
| Pamphlet | 247 | 32 | 13.0% |
| Instagram | 922 | 93 | 10.1% |

- Overall conversion was 23.3% (558 of 2,400).
- Enquiries contacted within 1 hour converted at 42.5%, against 10.0% after 24 hours.
- Within the same source, faster follow-up mattered for Referral and Google,
  but made little difference for Instagram and Pamphlet.

## Recommendations to test
1. Contact Google and Referral enquiries within 6 hours for one month, then compare conversion.
2. Review the quality of Instagram enquiries before spending more on that channel.
3. Track every enquiry that is never contacted.

## Limitations
- Simulated data, and correlation does not prove cause.
- Walk-ins are contacted almost immediately, which raises the "within 1 hour" result.
- No marketing cost data.

## How to run
```
pip install -r requirements.txt
python src/make_data.py
python src/clean.py
python src/run.py
```
