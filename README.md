# Data Analysis (Basics) — Python 🧠📊

This mini workspace is a **beginner-friendly** set of scripts for learning practical data analysis with Python: loading data, cleaning it, exploring patterns, and communicating results with plots.

The goal is to keep things **simple to run** while still teaching **real data-analysis thinking**.

---

## What “data analysis” really means 🧭

Data analysis is a cycle:

1. **Ask a question** (what do we want to learn?)
2. **Collect / load data** (CSV, Excel, database, API…)
3. **Clean & prepare** (fix missing values, bad types, duplicates)
4. **Explore (EDA)** (summaries, distributions, relationships)
5. **Model / test** (optional) (statistics, hypothesis tests, regression)
6. **Communicate** (plots + short written conclusions)
7. **Repeat** (new questions appear)

A good analyst is not someone who “knows every function” — it’s someone who:
- checks assumptions,
- validates results,
- and tells a clear story.

---

## Workspace layout 🗂️

Top level scripts:
- `challenge.py` — practice-style work (run it to see current behavior).
- `data-analysis-techniques.py` — notes and techniques you can reuse.
- `pandas.py` — pandas-focused examples (dataframes, selection, grouping).

Matplotlib basics:
- `Data-visualization-basics-with-matplotlib/`
  - `simple-line-plot.py`
  - `scatter-plot.py`
  - `bar-plot.py`
  - `histogram.py`
  - `customizing-plots.py`

---

## How to run the scripts ▶️

From the workspace folder:

```bash
python challenge.py
python data-analysis-techniques.py
python pandas.py

python Data-visualization-basics-with-matplotlib/simple-line-plot.py
```

If you see `ModuleNotFoundError` for pandas/matplotlib, install them:

```bash
python -m pip install pandas matplotlib
```

---

## The core ideas (deep, but beginner-friendly)

### 1) Data types matter (a lot) 🔎

Most analysis mistakes happen because values *look* numeric but are actually text.

Common type issues:
- numbers stored as strings: `"10"`, `"3.5"`
- currency symbols: `"$1,200"`
- dates stored as text: `"2026-01-20"`

In pandas, always inspect:
- `df.dtypes`
- `df.head()`
- `df.info()`

A classic fix:

```python
import pandas as pd

df["price"] = (
    df["price"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)
```


### 2) Missing values are not “bad” — they’re information 🧩

Missingness can mean:
- data wasn’t collected,
- the event didn’t happen,
- sensor failure,
- privacy redaction,
- or a pipeline bug.

Before filling missing values, answer:
- **How many** values are missing?
- Are they missing **randomly** or in a pattern?

Useful checks:
- `df.isna().sum()`
- `df.isna().mean().sort_values(ascending=False)`

Handling options:
- drop rows/columns (if small impact)
- fill with a constant (`0`, `"Unknown"`)
- fill with statistics (mean/median/mode)
- fill with group-aware values (median per category)


### 3) “Clean data” means consistent rules 🧼

Good cleaning is reproducible:
- Normalize text (trim whitespace, consistent case)
- Fix categories (e.g., `"NY"` vs `"New York"`)
- Remove duplicates intentionally

Examples:

```python
# Standardize a text column
name = df["city"].astype(str).str.strip().str.title()

# Remove duplicate rows
clean = df.drop_duplicates()
```


### 4) EDA: learn the shape of your data 🌍

EDA (Exploratory Data Analysis) is how you answer:
- “What does typical look like?”
- “What’s weird?”
- “What might drive the outcome?”

Start with:
- size: `df.shape`
- summary: `df.describe(numeric_only=True)`
- categories: `df["col"].value_counts()`
- relationships: `df.corr(numeric_only=True)` (careful: correlation is not causation)


### 5) Distributions: mean vs median 🧠

If your data is skewed (income, house prices, response time), the mean can be misleading.

- **Mean**: sensitive to outliers
- **Median**: robust center
- **IQR**: robust spread

Rule of thumb:
- if the histogram is skewed → consider median/IQR


### 6) Outliers: bugs, rare events, or the point of the study ⚠️

Outliers can be:
- data errors (extra zero, wrong unit)
- valid extremes (VIP customers, unusual days)

Before deleting outliers:
- confirm units (ms vs s, dollars vs cents)
- check data entry constraints
- compare with domain expectations


### 7) Aggregation: groupby is a superpower 🦾

Many real questions are “per group”:
- average sales **per region**
- median time **per device**
- count of events **per day**

Example:

```python
summary = (
    df.groupby("region")
      .agg(total_sales=("sales", "sum"),
           avg_sales=("sales", "mean"),
           n=("sales", "size"))
      .sort_values("total_sales", ascending=False)
)
```


### 8) Visualization: pick the right chart 🎨

- **Line plot** → trends over time
- **Histogram** → distribution of one numeric variable
- **Scatter plot** → relationship between two numeric variables
- **Bar plot** → compare categories

In this workspace, check the scripts in `Data-visualization-basics-with-matplotlib/` for each chart type.

A good plot has:
- clear title
- labeled axes + units
- sensible limits
- readable tick labels


### 9) Correlation ≠ causation 🧠🚫

A strong correlation can happen because:
- a third variable drives both,
- the relationship is reversed,
- or it’s coincidence.

To argue causation, you often need:
- experiments (A/B tests), or
- careful causal design (matching, diff-in-diff, instrumental variables), or
- domain proof.

---

## A practical checklist (use this every time) ✅

**Loading**
- Do columns match what you expect?
- Are dates parsed as dates?

**Cleaning**
- Missing values: how many? why?
- Duplicates: expected or not?
- Types: numeric columns actually numeric?

**EDA**
- Summary stats make sense?
- Any extreme values?
- Distributions: skewed?
- Relationships: any obvious patterns?

**Communication**
- Can you summarize the result in 2–3 sentences?
- Does the plot support the conclusion?

---

## Suggested learning path (fast + effective) 🚀

1. Run the matplotlib scripts to get comfortable with charts.
2. Use the pandas script to practice selection, filtering, and `groupby`.
3. In `challenge.py`, try adding:
   - basic `df.info()` checks,
   - one clean plot,
   - and a short “insight” printout.

---

## Notes about generated files 🧹

Python may create a `__pycache__/` folder when scripts run (compiled bytecode). It’s safe to delete; it will reappear if you run Python again.

---

If you want, tell me what dataset/problem you want to analyze next (CSV, Excel, etc.), and I can adapt `challenge.py` into a small end-to-end analysis template. 📌
