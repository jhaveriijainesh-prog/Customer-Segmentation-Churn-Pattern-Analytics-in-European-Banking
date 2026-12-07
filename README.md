# Customer Segmentation & Churn Pattern Analytics in European Banking

Descriptive churn analysis using a sample banking dataset. The work covers data validation, reproducible customer segmentation, churn comparisons, recommendations, analysis charts, and an interactive Streamlit dashboard.

> **Data note:** This is sample data, not actual bank-customer data. Findings are illustrative and must not be used to make operational decisions about real customers.

## Project status

| Phase | Status |
|---|---|
| Project understanding and planning | Complete |
| Step 1 — Environment setup and data audit | Complete |
| Step 2 — Data preparation and segment definitions | Complete |
| Step 3 — Churn analysis, recommendations, and charts | Complete |
| Step 4 — Streamlit dashboard | Complete |
| Step 5 — Research paper | Complete |
| Executive summary and final review | Planned |

## Key findings

- Overall churn is **20.37%** (2,037 of 10,000 customers).
- Germany has a **32.44%** churn rate (814 of 2,509), compared with 16.15% in France and 16.67% in Spain.
- Ages 46–59 have the highest overall rate (**51.10%**, 810 of 1,585). The Germany × 46–59 group is **67.28%** (331 of 492).
- Inactive customers have a **26.85%** rate, versus **14.27%** for active customers.
- Positive-balance groups are near 24%; balance and estimated salary are not direct measures of customer profitability.

These are descriptive associations, not causes. Small subgroups and overlapping customer characteristics require cautious interpretation. See the [full project report](project-report.md) for all segment tables, limitations, and recommendations.

## Research paper

The paper presents the exploratory analysis, segment and cross-segment results, recommendations, and limitations. The supplied guide specifies the executive-summary length but does not state a paper length or formal citation rubric; the paper therefore uses a standard descriptive structure and transparent author-date citations.

- [Research paper (Markdown)](research-paper.md)
- [Research paper (PDF)](reports/research-paper.pdf)

## Dashboard screenshots

These are screenshots of the running Streamlit interface, separate from the analysis figures below. Sidebar filters apply across all three tabs; the screenshot captures the main view with the sidebar collapsed.

### Overview

![Dashboard overview with filtered-cohort KPIs and churn charts](reports/screenshots/dashboard-overview.png)

### Segment analysis

![Dashboard segment analysis with geographic, age, and activity drill-downs](reports/screenshots/dashboard-segment-analysis.png)

### Financial profile

![Dashboard financial profile with balance-group comparisons](reports/screenshots/dashboard-financial-profile.png)

## Analysis visualizations

The static figures below show churn rates together with the underlying counts. They complement the dashboard screenshots and are not captures of the application interface.

### Geography

![Churn rate by geography](reports/figures/01_churn_by_geography.png)

### Age and geography

![Churn rate by age group and geography](reports/figures/02_churn_by_age_and_geography.png)

### Activity and tenure

![Churn rate by activity status and tenure](reports/figures/03_churn_by_activity_and_tenure.png)

### Balance groups

![Churn rate by balance group](reports/figures/04_churn_by_balance_group.png)

## Reproduce the analysis

Use PowerShell from the repository root. Python 3.14 was used for the current environment.

```powershell
# Create/activate an environment if needed
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt

# Validate and prepare the analysis dataset
python prepare_data.py

# Generate the Step 3 charts
python create_churn_charts.py

# Launch the Step 4 dashboard
python -m streamlit run app.py

# Generate the research-paper PDF
python generate_project_report.py --source research-paper.md --output reports/research-paper.pdf

# Rebuild the Markdown/PDF project report
python generate_project_report.py
```

PDF generation uses the pinned `mistune` dependency and a locally installed Microsoft Edge or Chrome browser in headless print-to-PDF mode.

The generated customer-level dataset is saved to `data/processed/european_bank_segmented.csv`; that folder is intentionally git-ignored. The four PNG charts are saved in `reports/figures/`.

## Repository map

| Path | Purpose |
|---|---|
| `European_Bank.csv` | Original sample dataset; retained unchanged |
| `European_Banking_Churn_Project_Guide.md` | Project requirements and analytical objectives |
| `execution-plan.md` | Schedule and planned phases |
| `data-audit.md` | Structural and value validation notes |
| `prepare_data.py` | Validates source data and assigns the approved segments |
| `segmentation-summary.md` | Segment definitions, counts, and boundary checks |
| `create_churn_charts.py` | Reproducible chart generation and total checks |
| `app.py` | Interactive Streamlit dashboard and shared filters |
| `research-paper.md` | EDA research paper with findings, recommendations, and limitations |
| `reports/figures/` | Generated Step 3 chart images |
| `reports/screenshots/` | Verified screenshots of the three dashboard tabs |
| `reports/research-paper.pdf` | Formatted research-paper PDF with analysis figures |
| `project-report.md` | Detailed project history, results, and decisions |
| `reports/project-report.pdf` | Formatted report with analysis figures and dashboard screenshots |
| `project-memory.md` | Ongoing project handoff and detailed progress log |

## Approved segment definitions

| Dimension | Groups |
|---|---|
| Age | Under 30; 30–45; 46–59; 60+ |
| Credit score | Low: ≤607; medium: 608–696; high: ≥697 |
| Tenure | New: 0–3 years; mid-term: 4–6; long-term: 7–10 |
| Balance | Zero; low positive: >0 through 119,839.69; high positive: >119,839.69 |

The cutoffs were selected without using the churn outcome. `CustomerId` is retained only as a record key; `Surname` and the constant `Year` are excluded from analytical comparisons.

## Report and project notes

- [Detailed Markdown report](project-report.md)
- [PDF report](reports/project-report.pdf)
- [Data audit](data-audit.md)
- [Segmentation summary](segmentation-summary.md)
- [Project execution plan](execution-plan.md)
- [Project progress and handoff log](project-memory.md)

## Interpretation and limitations

- Group rates describe this dataset; they do not establish that a demographic, location, balance, or activity status causes churn.
- The source has no useful time variation (`Year` is 2025 for every row), and the comparisons do not adjust for overlapping factors.
- Estimated salary and account balance are not bank revenue, profitability, or customer lifetime value.
- The three- and four-product groups are small (266 and 60 customers); their high rates are especially uncertain.
- Recommendations are hypotheses for further investigation using suitable real operational data and controlled evaluation—not customer targeting instructions.

## Next work

Prepare the required 200–300-word executive summary, then complete the final review against the project guide. Churn prediction remains optional and deferred until required deliverables are complete.
