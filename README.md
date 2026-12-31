# Customer Segmentation & Churn Pattern Analytics in European Banking

An exploratory analysis of customer churn in a supplied European banking sample. The project validates and segments the data, compares churn rates across customer groups, and presents the findings in an executive summary, research paper, and interactive dashboard.

> **Data scope:** The project owner confirms that the 10,000-record dataset is synthetic. Its source, generation method, and license are undocumented. Findings describe this file only and are not verified results for a real bank or suitable for customer-level decisions.

## Project overview

- Validates the supplied data and creates reproducible age, credit-score, tenure, and balance segments.
- Compares churn counts and within-group rates across geography, age, gender, credit score, tenure, balance, product count, credit-card ownership, and activity.
- Examines selected joint comparisons, including geography by age and activity by tenure.
- Provides static analysis charts and a Streamlit dashboard with shared filters and three views: overview, segment analysis, and financial profile.
- Documents the methods, findings, recommendations, and limitations in a research paper.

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

## Analysis visualizations

The static figures show churn rates together with underlying counts.

### Geography

![Churn rate by geography](reports/figures/01_churn_by_geography.png)

### Age and geography

![Churn rate by age group and geography](reports/figures/02_churn_by_age_and_geography.png)

### Activity and tenure

![Churn rate by activity status and tenure](reports/figures/03_churn_by_activity_and_tenure.png)

### Balance groups

![Churn rate by balance group](reports/figures/04_churn_by_balance_group.png)

## Methodology

Churn rate is calculated as the number of records marked exited in a group divided by the total records in that group. Counts are shown with rates so group sizes remain visible. The analysis is descriptive and does not fit a predictive or causal model.

| Dimension | Groups |
|---|---|
| Age | Under 30; 30–45; 46–59; 60+ |
| Credit score | Low: ≤607; medium: 608–696; high: ≥697 |
| Tenure | New: 0–3 years; mid-term: 4–6; long-term: 7–10 |
| Balance | Zero; low positive: >0 through 119,839.69; high positive: >119,839.69 |

Segment cutoffs were selected without using the churn outcome. `CustomerId` is used only as a record key. `Surname` and the constant `Year` field are excluded from analytical comparisons.

## Reproduce the analysis

The workflow was validated with Python 3.14. Run these commands from the repository root in PowerShell:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt

# Validate the source data and create the segmented dataset
python prepare_data.py

# Generate the analysis charts
python create_churn_charts.py

# Run dashboard filter regression tests
python -m unittest discover -s tests -v

# Run the interactive dashboard
python -m streamlit run app.py

# Generate the research-paper PDF
python generate_project_report.py --source research-paper.md --output reports/research-paper.pdf

# Generate the formal project-report PDF
python generate_project_report.py
```

PDF generation requires Microsoft Edge or Google Chrome installed locally. The processed customer-level dataset is written to `data/processed/european_bank_segmented.csv`; that generated directory is git-ignored. Static charts are written to `reports/figures/`.

## Deploy the dashboard

The app creates the processed dataset from the tracked `European_Bank.csv` the first time it starts, so the generated customer-level file does not need to be committed. To publish with Streamlit Community Cloud:

1. Push the project branch to GitHub.
2. In Streamlit Community Cloud, create an app from this repository and select the `work/churn-analysis` branch and `app.py` as the main file.
3. Deploy the app and open its URL to confirm the dashboard loads before sharing the link.

The app and repository are currently public. The dataset is synthetic as confirmed by the project owner, but its source and license are undocumented. The dashboard displays aggregate summaries, not customer-level rows.

## Project files

| Path | Description |
|---|---|
| `European_Bank.csv` | Supplied sample dataset (retained unchanged) |
| `European_Banking_Churn_Project_Guide.md` | Original project brief and deliverable requirements |
| `European_Banking_Churn_Project_Guide.pdf` | PDF copy of the project brief |
| `prepare_data.py` | Data validation and segment creation |
| `create_churn_charts.py` | Reproducible chart generation and total checks |
| `app.py` | Interactive Streamlit dashboard |
| `executive-summary.md` | Stakeholder-focused summary of the findings and recommendations |
| `reports/executive-summary.pdf` | Formatted executive summary |
| `research-paper.md` | Research paper with results, recommendations, and limitations |
| `reports/research-paper.pdf` | Formatted research-paper PDF |
| `reports/figures/` | Static analysis charts |
| `reports/screenshots/` | Dashboard screenshots |
| `data-audit.md` | Data validation details |
| `segmentation-summary.md` | Segment definitions and counts |
| `project-report.md` | Formal report covering methods, results, dashboard, recommendations, and limitations |
| `reports/project-report.pdf` | PDF version of the formal project report |

## Limitations

- Results describe the supplied sample only; provenance and sampling frame are undocumented.
- Group rates are unadjusted and do not establish that a characteristic causes churn.
- The `Year` field has no useful variation, so the data does not support a churn timeline or time-to-event analysis.
- Account balance and estimated salary are not measures of bank revenue, profitability, or customer lifetime value.
- The three- and four-product groups contain 266 and 60 records, respectively; their high observed rates should be interpreted cautiously.
- Recommendations are hypotheses for further investigation using suitable operational data, not customer-targeting instructions.
