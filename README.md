# Sales Insights Dashboard — Portfolio Starter

A minimal end-to-end project you can fork and adapt for your data analyst portfolio.

## What this includes
- **Raw-ish data**: `data/sample_sales.csv`
- **Interactive dashboard**: `Streamlit` app with filters, KPIs, and charts.
- **Case study template** in this README to document your process and decisions.

## Quickstart

```bash
# 1) Create and activate a virtual environment (optional but recommended)
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 2) Install deps
pip install -r requirements.txt

# 3) Run the app
streamlit run app.py
```

Then open the local URL shown in the terminal.

---

## Case Study (Fill this in before sharing)

**Title**: Sales Insights for Q1 2024  
**Role**: Data Analyst (end-to-end)  
**Tools**: Python (pandas, Streamlit), GitHub

### 1) Problem Statement
- What business question are you answering?
- Success metric(s): e.g., Increase revenue by X%, reduce churn by Y%.

### 2) Data
- Source: `data/sample_sales.csv` (replace with your own real dataset later).
- Shape & granularity: one row per order per day.
- Data quality issues you handled (missing values, outliers, types).

### 3) Approach
- EDA highlights: interesting trends or anomalies.
- KPI definitions: Revenue, Units, AOV.
- Transformations/aggregations used.

### 4) Dashboard
- Target users & decisions enabled.
- Key interactions & why they matter.
- Screenshots/GIFs of the UI.

### 5) Insights → Actions
- 3–5 actionable recommendations.
- Impact & next steps (what would you do with more time/data).

### 6) Reflection
- What you learned, tradeoffs, and future improvements.

---

## Folder Structure

```
da-portfolio-starter/
├─ app.py
├─ requirements.txt
├─ data/
│  └─ sample_sales.csv
└─ README.md
```

---

## Deploy (free & fast)

- Push this folder to a **public GitHub repo**.
- Go to **Streamlit Community Cloud**, set the repo and `app.py` as the entrypoint.
- Add a badge or link in your portfolio so recruiters can click and explore the live app.

---

## Make it Yours (Ideas)

- Replace `sample_sales.csv` with real data (Kaggle/open data portals).
- Add derived metrics (YoY, MoM, rolling averages).
- Add anomaly flags/a “what changed?” summary.
- Add a **download filtered data** button.
- Add a **SQL-to-pandas** section showing the same logic in SQL.
- Dockerize for “engineering polish.”
