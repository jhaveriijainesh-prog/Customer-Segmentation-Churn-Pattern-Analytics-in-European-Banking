# Customer Segmentation & Churn Pattern Analytics in European Banking

An exploratory analysis of customer churn in a supplied European banking sample. The project validates and segments the data, compares churn rates across customer groups, and presents the findings in an executive summary, research paper, and interactive dashboard.

> **Data scope:** The project owner confirms that the 10,000-record dataset is synthetic. Its source, generation method, and license are undocumented. Findings describe this file only and are not verified results for a real bank or suitable for customer-level decisions.

## Project overview

- Validates the supplied data and creates reproducible age, credit-score, tenure, and balance segments.
- Compares churn counts and within-group rates across geography, age, gender, credit score, tenure, balance, product count, credit-card ownership, and activity.
- Examines selected joint comparisons, including geography by age and activity by tenure.
- Provides static analysis charts and a Streamlit dashboard with shared filters and three views: overview, segment analysis, and financial profile.
- Documents the methods, findings, recommendations, and limitations in a research paper.

## Application architecture

| Layer | Implementation |
|---|---|
| Frontend | `app.py` uses Streamlit to render the filter sidebar, Overview, Segment analysis, and Financial profile tabs, with interactive metrics, charts, and tables. |
| Data processing | `prepare_data.py` validates the synthetic CSV and creates analysis segments. `app.py` filters the prepared data and calculates aggregate results. |
| Backend services | There is no separate API server or database; the Streamlit application and data processing run in Python. |
| Static charts | `create_churn_charts.py` generates the reproducible analysis figures. |

## Key findings

- Overall recorded churn is **20.37%** (2,037 of 10,000 records).
- Germany has a **32.44%** rate (814 of 2,509), compared with 16.15% in France and 16.67% in Spain.
- Ages 46–59 have the highest marginal age-group rate (**51.10%**, 810 of 1,585). The Germany-by-age-46–59 group is **67.28%** (331 of 492).
- Inactive records have a **26.85%** rate, compared with **14.27%** for active records.
- Positive-balance groups are near 24%; balance and estimated salary do not measure profitability or customer lifetime value.

These are descriptive, unadjusted associations. They do not establish causes or account for overlapping characteristics. See the [research paper](research-paper.md) for the full analysis and discussion.

## Dashboard

The dashboard offers an overview, segment comparisons, and financial-profile views. The screenshots below show the application interface; they are separate from the static analysis figures.

**Live dashboard:** [Open the European Bank Churn Explorer](https://jhaveriijainesh-bank-churn-dashboard.streamlit.app/)

The Streamlit app and GitHub repository are public. Anyone can view the dashboard and repository files, including the synthetic dataset.

Sidebar filters are applied together. If a combination returns no records, add values to one or more filters or set activity and credit-card ownership to **All**.

### Overview

![Dashboard overview with filtered-cohort KPIs and churn charts](reports/screenshots/dashboard-overview.png)

### Segment analysis

![Dashboard segment analysis with geographic, age, and activity drill-downs](reports/screenshots/dashboard-segment-analysis.png)

### Financial profile

![Dashboard financial profile with balance-group comparisons](reports/screenshots/dashboard-financial-profile.png)

## Methodology

Churn rate is calculated as the number of records marked exited in a group divided by the total records in that group. Counts are shown with rates so group sizes remain visible. The analysis is descriptive and does not fit a predictive or causal model.

| Dimension | Groups |
|---|---|
| Age | Under 30; 30–45; 46–59; 60+ |
| Credit score | Low: ≤607; medium: 608–696; high: ≥697 |
| Tenure | New: 0–3 years; mid-term: 4–6; long-term: 7–10 |
| Balance | Zero; low positive: >0 through 119,839.69; high positive: >119,839.69 |

Segment cutoffs were selected without using the churn outcome. `CustomerId` is used only as a record key. `Surname` and the constant `Year` field are excluded from analytical comparisons.

## Run and test locally

Run these commands from the repository root:

```shell
python -m venv .venv
# Activate the virtual environment for your operating system.
python -m pip install -r requirements.txt

# Validate the data and create the segmented dataset.
python prepare_data.py

# Generate static charts.
python create_churn_charts.py

# Run focused dashboard filter tests.
python -m unittest discover -s tests -v

# Start the interactive dashboard.
python -m streamlit run app.py
```

The processed dataset is generated locally at `data/processed/european_bank_segmented.csv` and is excluded from Git. Static charts are written to `reports/figures/`.

## Project files

| Path | Description |
|---|---|
| `European_Bank.csv` | Supplied sample dataset (retained unchanged) |
| `app.py` | Streamlit frontend and interactive analysis |
| `prepare_data.py` | Data validation and segmentation |
| `create_churn_charts.py` | Static figure generation |
| `tests/test_app.py` | Dashboard filter regression tests |
| `research-paper.md` / `reports/research-paper.pdf` | Research paper |
| `executive-summary.md` / `reports/executive-summary.pdf` | Executive summary |
| `project-report.md` / `reports/project-report.pdf` | Detailed project report |
| `reports/screenshots/` | Dashboard screenshots |
| `reports/figures/` | Static analysis charts |

## Limitations

- Results describe the synthetic dataset only; source, generation method, sampling frame, and license are undocumented.
- Group rates are unadjusted and do not establish that a characteristic causes churn.
- The `Year` field has no useful variation, so the data does not support a churn timeline or time-to-event analysis.
- Account balance and estimated salary are not measures of bank revenue, profitability, or customer lifetime value.
- The three- and four-product groups contain 266 and 60 records, respectively; their high observed rates should be interpreted cautiously.
- Recommendations are hypotheses for further investigation using suitable operational data, not customer-targeting instructions.
