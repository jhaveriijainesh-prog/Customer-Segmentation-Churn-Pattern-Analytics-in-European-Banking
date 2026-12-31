# Customer Segmentation & Churn Pattern Analytics in European Banking

**Project report — methods, findings, dashboard, and recommendations**

> **Scope:** This report describes a 10,000-record synthetic dataset, as confirmed by the project owner. Its source, generation method, and license are undocumented; results are not verified findings about a real bank and must not be used to make decisions about individual customers.

## Executive overview

This project audited and segmented a supplied European banking dataset, compared recorded exits across customer groups, and delivered a research paper, stakeholder summary, reproducible charts, and an interactive dashboard. The sample contains 2,037 records marked as exited, an overall rate of 20.37%. The highest observed rates include Germany (32.44%), ages 46–59 (51.10%), and the Germany-by-age-46–59 group (67.28%). Inactive records also have a higher observed rate than active records (26.85% versus 14.27%).

These are descriptive, unadjusted differences within this file. They do not show that a characteristic caused an exit or establish that the sample represents a wider customer population. The results are best used to frame questions for validation on properly sourced, representative operational data.

## Objectives

- Measure the overall recorded exit rate and compare rates across available customer dimensions.
- Make group sizes visible alongside rates to avoid over-interpreting small segments.
- Examine selected combinations, including geography by age and activity by tenure.
- Present the results in reproducible charts and a filterable, aggregate-only dashboard.
- Document interpretation limits and responsible next steps.

## Data and analytical method

The raw `European_Bank.csv` file contains 10,000 records and 14 columns. Structural checks found no malformed rows, missing values, or duplicate `CustomerId` values. The binary outcome `Exited` records 7,963 retained and 2,037 exited customers. The data audit checks format and consistency; it cannot establish the dataset's provenance or the factual accuracy of its values.

`CustomerId` is retained only as a record key. `Surname` is identifying text, and `Year` is constant at 2025; neither is used as an analytical feature. The raw file is left unchanged. A preparation script creates the analysis segments and validates their boundaries and counts before writing the generated dataset locally.

The churn rate for each group is calculated as:

**Group churn rate = records marked exited in the group ÷ all records in the group × 100**

Counts accompany rates throughout the analysis. Segment cutoffs were selected without using the `Exited` outcome.

| Dimension | Groups |
|---|---|
| Age | Under 30; 30–45; 46–59; 60+ |
| Credit score | Low: 607 or below; medium: 608–696; high: 697 or above |
| Tenure | New: 0–3 years; mid-term: 4–6 years; long-term: 7–10 years |
| Balance | Zero; low positive: above 0 through 119,839.69; high positive: above 119,839.69 |

Age 60 belongs to the `60+` group. Credit score bands use the observed 33rd and 67th percentile boundaries; positive-balance groups are divided at the observed median.

## Key findings

| Comparison | Exited / records | Observed rate |
|---|---:|---:|
| Overall sample | 2,037 / 10,000 | 20.37% |
| Germany | 814 / 2,509 | 32.44% |
| France | 810 / 5,014 | 16.15% |
| Spain | 413 / 2,477 | 16.67% |
| Age 46–59 | 810 / 1,585 | 51.10% |
| Germany and age 46–59 | 331 / 492 | 67.28% |
| Inactive records | 1,302 / 4,849 | 26.85% |
| Active records | 735 / 5,151 | 14.27% |

Germany has the highest observed country rate in this sample. The 46–59 age band has the highest marginal age-group rate, and the Germany-by-age-46–59 combination is higher still. Those patterns overlap: the combined group is not an independent or adjusted effect.

The inactive-versus-active difference remains between 12.37 and 12.82 percentage points within each tenure band. This consistency is descriptive only and does not demonstrate that inactivity precedes or causes exit.

![Recorded churn rates by activity and tenure](reports/figures/03_churn_by_activity_and_tenure.png)

![Recorded churn rate by geography](reports/figures/01_churn_by_geography.png)

![Recorded churn rate by age group and geography](reports/figures/02_churn_by_age_and_geography.png)

Balance-group rates are 13.82% for zero balance, 24.00% for low positive balance, and 24.16% for high positive balance. Balance and estimated salary are not measures of revenue, profitability, or customer lifetime value; this dataset cannot quantify financial exposure.

All 60 records in the four-product group are marked as exited. This small, unusual segment warrants checks of the data definition, cohort composition, and product coding before any business interpretation.

![Recorded churn rate by balance group](reports/figures/04_churn_by_balance_group.png)

## Interactive dashboard

The Streamlit dashboard presents aggregate summaries in three views:

- **Overview:** cohort-level counts and rates with geography, age, and tenure comparisons.
- **Segment analysis:** selectable segment comparisons and age-by-geography and activity-by-tenure drill-downs.
- **Financial profile:** exploratory balance-group comparisons and estimated-salary summaries, with an explicit caveat that these are not measures of customer value.

Shared filters update the displayed cohort and are applied together. Some combinations can return no matching records; the dashboard explains how to broaden those filters. The dashboard reports aggregate counts and rates; it does not display customer identifiers or row-level records.

### Application architecture

The frontend and application logic are implemented together in the Streamlit app. `app.py` renders the filter sidebar and three dashboard views, then calculates aggregate summaries for the selected cohort. `prepare_data.py` validates the supplied synthetic CSV and creates the segmented dataset. There is no separate API service or database. `create_churn_charts.py` produces static figures for the reports.

If the generated dataset is absent, the app runs the existing validation and preparation workflow from the tracked source CSV on startup. The generated customer-level file remains in the git-ignored `data/processed/` directory, so deployment does not require committing a second copy of row-level data. The README documents the application architecture and local run/test instructions.

**Live deployment:** [European Bank Churn Explorer](https://jhaveriijainesh-bank-churn-dashboard.streamlit.app/), hosted on Streamlit Community Cloud from `work/churn-analysis`. The app and GitHub repository are public, so anyone can view the dashboard and repository files. The live smoke test loaded the dashboard and showed 10,000 customers, 2,037 churners, and a 20.37% churn rate. The project owner confirmed that the dataset is synthetic; its source, generation method, and license remain undocumented.

![Dashboard overview](reports/screenshots/dashboard-overview.png)

![Dashboard segment analysis](reports/screenshots/dashboard-segment-analysis.png)

![Dashboard financial profile](reports/screenshots/dashboard-financial-profile.png)

## Recommendations

1. **Validate the source before acting.** Confirm dataset provenance, sampling frame, time period, and definitions for exit, activity, and product count.
2. **Repeat the analysis on representative operational data.** Use timestamped records and consistent cohort definitions to check whether the observed differences persist over time.
3. **Investigate, do not assume, segment differences.** Review country and age patterns alongside service, product, and tenure context; the current comparisons are unadjusted and do not identify causes.
4. **Audit the four-product result.** Verify the small group's records and business meaning before treating its 100% observed rate as a signal.
5. **Use defensible customer-value measures.** Obtain appropriately defined revenue, cost, or lifetime-value data before estimating financial exposure.
6. **Evaluate any future intervention responsibly.** Establish a credible comparison group and apply privacy, fairness, and governance safeguards before considering customer-level use.

## Limitations and responsible interpretation

- Dataset provenance, sampling frame, and license are undocumented. Findings describe this file and are not generalizable without further validation.
- The group rates are descriptive and unadjusted. Overlapping attributes, unobserved factors, and selection effects are not controlled.
- `Year` is constant at 2025, so the data does not support a churn timeline, trend, or time-to-event analysis.
- Balance and estimated salary do not measure profitability, revenue, or customer lifetime value.
- The four-product group contains only 60 records. Its observed rate is sensitive to data definitions and should not be treated as a stable estimate.
- The project does not build or validate a predictive model. Its comparisons must not be used to target or differentiate individual customers.

## Reproducibility and deliverables

The analysis workflow was validated with Python 3.14. Run the following commands from the repository root in PowerShell:

```powershell
python -m pip install -r requirements.txt
python prepare_data.py
python create_churn_charts.py
python -m unittest discover -s tests -v
python -m streamlit run app.py
```

Generate the formal project report, research paper, and executive summary PDFs with:

```powershell
python generate_project_report.py
python generate_project_report.py --source research-paper.md --output reports/research-paper.pdf
python generate_project_report.py --source executive-summary.md --output reports/executive-summary.pdf
```

PDF generation requires Microsoft Edge or Google Chrome. The processed dataset is written to the git-ignored `data/processed/` directory; the dashboard recreates it at startup when absent. Charts are written to `reports/figures/`.

| Deliverable | Purpose |
|---|---|
| [README](README.md) | Project overview, key findings, setup, and dashboard screenshots |
| [Research paper](research-paper.md) | Detailed analysis, tables, discussion, and references |
| [Executive summary](executive-summary.md) | Concise stakeholder-focused findings and recommendations |
