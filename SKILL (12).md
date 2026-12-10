---
name: sandbox-data-analysis
description: Analyze a CSV or spreadsheet export by having the agent write pandas and matplotlib code and execute it inside an isolated E2B sandbox, returning printed findings and chart PNGs. Use when asked to analyze, chart or summarize a dataset and the code should not run on the user's own machine.
---

# Sandbox Data Analysis

The agent writes the analysis; the sandbox runs it. Results (stdout and charts) come back; nothing executes locally. Good for program metrics, campaign exports, usage data, or any file someone hands you.

## When to use
- "What's in this export?", "chart signups by week", "which cohort activated fastest?"
- Data from a partner or customer you do not want to execute code against locally.

## Requirements
- `pip install e2b-code-interpreter`
- `E2B_API_KEY` set.

## Process
1. **Profile first.** Write a short script that prints shape, dtypes, null counts and `head()`. Run it:
   ```bash
   python scripts/analyze_csv.py data.csv profile.py
   ```
2. **Ask or infer the question.** Restate it in one line before writing analysis code.
3. **Write the analysis** to a `.py` file. Read from `/home/user/data.csv`. Print every number you will quote. Call `plt.show()` for each chart so the sandbox returns it as a PNG.
4. **Run it.** The script echoes stdout and saves charts to `./out/`.
5. **Iterate.** If `execution.error` is set, read the traceback, fix, rerun.
6. **Report** findings with the figures exactly as printed. Never round or restate numbers you did not compute.

## Example analysis file
```python
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("/home/user/data.csv", parse_dates=["signup_date"])
weekly = df.set_index("signup_date").resample("W")["account_id"].nunique()
print(weekly.tail(8).to_string())

weekly.plot(title="Weekly signups")
plt.ylabel("accounts")
plt.tight_layout()
plt.show()
```

## Quality checks
- [ ] Every figure in the write-up appears in the printed output.
- [ ] Charts are labelled (title, axis units).
- [ ] The sandbox was killed at the end (the script does this in `finally`).
