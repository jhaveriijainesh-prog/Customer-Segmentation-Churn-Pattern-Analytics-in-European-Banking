# Customer Segmentation & Churn Pattern Analytics in European Banking

## Detailed Project Report

**Report date:** 7 December 2026

**Project status:** Required deliverables and final review complete

**Working branch:** `work/churn-analysis`

> **Data-use warning:** The project handoff confirms that the dataset is sample data, not real bank-customer data. Results below are descriptive and illustrative. They are not validated findings about a real bank and must not be used to make decisions about actual customers.

## 1. Executive overview

This project prepares and analyzes a 10,000-row sample banking dataset to understand how customer churn varies across geography, age, gender, credit score, tenure, balance, number of products, credit-card ownership, and activity status. Work to date includes an initial audit, documented segment rules, a reusable data-preparation script, validated churn tables, deeper cross-segment comparisons, evidence-based follow-up recommendations, four reproducible charts, a three-tab Streamlit dashboard with shared cohort filters, and a descriptive EDA research paper.

There are 2,037 churners and 7,963 retained customers, for an overall churn rate of **20.37%**. The most notable descriptive patterns are a higher churn rate in Germany (32.44%), in the 46–59 age group (51.10%), and among inactive customers (26.85% versus 14.27% among active customers). Within every geography, the 46–59 group has the highest rate; Germany’s 46–59 cell is 67.28% (331 of 492).

These associations do not establish cause. Customer groups overlap, there is no useful time variation, and the sample is not actual customer data. Balance and estimated salary are not measures of profitability. Findings are therefore framed as questions for investigation, not business conclusions or customer-level targeting rules.

## 2. Scope, objectives, and schedule

The project guide calls for an overall churn measure, segment and geographic comparisons, high-value-customer exploration, engagement and tenure analysis, a Streamlit dashboard, a research paper, and a 200–300-word executive summary. Churn prediction is optional and deferred until required deliverables are complete.

The working schedule began on 29 November 2026, with a two-week target of 13 December 2026. The formal January 2027 deadline, exact date, rubric, and research-paper length remain unconfirmed.

| Planned phase | Work |
|---|---|
| Days 1–2 | Set up Python, review requirements, audit the raw data |
| Days 3–4 | Prepare analysis fields and define segments |
| Days 5–7 | Compare churn, investigate interactions, summarize findings, create charts |
| Days 8–10 | Build and validate the Streamlit dashboard |
| Days 11–12 | Draft the research paper |
| Days 13–14 | Write the 200–300-word executive summary and complete final checks |

## 3. Step 1 — Environment setup and data audit

### 3.1 Project and dataset review

The project guide, sample CSV, and project documentation were reviewed to identify the required deliverables and analysis dimensions. The source file is `European_Bank.csv`; it contains 10,000 rows and 14 columns, including `Exited` as the outcome.

The project plan and handoff log were created to preserve the scope, schedule, decisions, validation, and next actions. The data was confirmed as sample data, rather than actual customer data.

### 3.2 Environment and repository setup

- Created the project virtual environment at `.venv` using Python 3.14.7.
- Pinned the initial project dependencies in `requirements.txt`.
- Configured `.gitignore` to exclude the virtual environment, Python caches, local processed customer rows, and secrets.
- Kept the raw source CSV unchanged.
- Used the existing working branch and project remote for sequential work.

### 3.3 Audit checks and results

| Check | Result |
|---|---|
| Row and column count | 10,000 rows × 14 columns |
| Missing values | None found |
| Malformed rows | None found |
| Unique customer identifiers | 10,000 unique `CustomerId` values |
| Target | 7,963 retained (`Exited=0`); 2,037 exited (`Exited=1`) |
| Overall churn | 2,037 / 10,000 = 20.37% |
| Binary fields | `Exited`, `HasCrCard`, and `IsActiveMember` contain only 0 and 1 |
| Geography | France, Germany, Spain |
| Gender | Female, Male |
| Observed numeric ranges | Credit score 350–850; age 18–92; tenure 0–10; balance 0–250,898.09; products 1–4; estimated salary 11.58–199,992.48 |
| `Year` | 2025 for every record; no temporal variation |

Because `CustomerId` is an identifier, it is retained only as a record key and not compared as an analytical feature. `Surname` is identifying text and is excluded. `Year` has no variation and is excluded from segment comparisons until its meaning is clarified.

### 3.4 Step 1 validation and version history

Recorded checks included dependency health (`pip check`), data assertions, `git diff --check`, and confirmation that `.venv` is ignored. The audit and setup were committed as `abe2322` (`Complete Step 1 data audit and environment setup`), then fast-forward merged to `main` and pushed. The working tree was reported clean at that milestone.

## 4. Step 2 — Data preparation and segment definitions

### 4.1 Preparation behavior

`prepare_data.py` reads the raw CSV without modifying it. It validates required columns, expected row count, missing values, unique customer keys, non-negative balances, and tenure range. It retains `CustomerId` as a key and `Exited` as the target, drops `Surname` and constant `Year`, assigns the four approved segmentation fields, verifies that every record is assigned, and writes `data/processed/european_bank_segmented.csv`.

The generated row-level CSV is excluded from Git through `data/processed/` in `.gitignore`. It can be regenerated locally:

```powershell
.\.venv\Scripts\python.exe prepare_data.py
```

### 4.2 Approved boundaries and counts

Cutoffs were finalized after inspecting the observed distributions and without using the churn outcome.

| Dimension | Approved definition | Customers |
|---|---|---:|
| Age | Under 30 | 1,641 |
| Age | 30–45 | 6,248 |
| Age | 46–59 | 1,585 |
| Age | 60+ | 526 |
| Credit score | Low: ≤607 | 3,320 |
| Credit score | Medium: 608–696 | 3,415 |
| Credit score | High: ≥697 | 3,265 |
| Tenure | New: 0–3 years | 3,505 |
| Tenure | Mid-term: 4–6 years | 2,968 |
| Tenure | Long-term: 7–10 years | 3,527 |
| Balance | Zero | 3,617 |
| Balance | Low positive: >0 through 119,839.69 | 3,192 |
| Balance | High positive: >119,839.69 | 3,191 |

Age 60 belongs to `60+`, making the age ranges non-overlapping. Credit-score cutoffs use the observed 33rd and 67th percentile values (607 and 696). Positive balances are split at their observed median (119,839.69), while zero balances remain their own group.

### 4.3 Step 2 validation and version history

The prepared dataset retained all 10,000 records, kept unique customer keys, excluded `Surname` and `Year`, retained `Exited`, and assigned every customer to exactly one category in each segment field. Group totals matched independently checked counts. Boundary cases passed for ages 30/46/60, credit scores 607/608/696/697, tenure 3/4/6/7, and balances 0/0.01/119,839.69/119,839.70.

Step 2 was committed as `44e890c` (`Prepare analysis data and define customer segments`) and pushed on the working branch. The Step 1 and Step 2 implementation was later fast-forwarded to `main`.

## 5. Step 3 — Churn analysis

### 5.1 Measures and validation

For each group:

- **Churn rate** = churners in the group ÷ customers in the group.
- **Share of all churners** = churners in the group ÷ 2,037 total churners.

Counts are shown with rates so small groups and the scale of churn are visible. Every dimension-level table reconciled to 10,000 customers and 2,037 churners.

### 5.2 Initial segment comparisons

| Dimension | Segment | Customers | Churners | Churn rate | Share of churners |
|---|---|---:|---:|---:|---:|
| Geography | France | 5,014 | 810 | 16.15% | 39.76% |
| Geography | Germany | 2,509 | 814 | 32.44% | 39.96% |
| Geography | Spain | 2,477 | 413 | 16.67% | 20.27% |
| Gender | Female | 4,543 | 1,139 | 25.07% | 55.92% |
| Gender | Male | 5,457 | 898 | 16.46% | 44.08% |
| Age | Under 30 | 1,641 | 124 | 7.56% | 6.09% |
| Age | 30–45 | 6,248 | 956 | 15.30% | 46.93% |
| Age | 46–59 | 1,585 | 810 | 51.10% | 39.76% |
| Age | 60+ | 526 | 147 | 27.95% | 7.22% |
| Credit score | Low | 3,320 | 713 | 21.48% | 35.00% |
| Credit score | Medium | 3,415 | 673 | 19.71% | 33.04% |
| Credit score | High | 3,265 | 651 | 19.94% | 31.96% |
| Tenure | New (0–3) | 3,505 | 741 | 21.14% | 36.38% |
| Tenure | Mid-term (4–6) | 2,968 | 608 | 20.49% | 29.85% |
| Tenure | Long-term (7–10) | 3,527 | 688 | 19.51% | 33.78% |
| Balance | Zero balance | 3,617 | 500 | 13.82% | 24.55% |
| Balance | Low positive balance | 3,192 | 766 | 24.00% | 37.60% |
| Balance | High positive balance | 3,191 | 771 | 24.16% | 37.85% |
| Products | 1 | 5,084 | 1,409 | 27.71% | 69.17% |
| Products | 2 | 4,590 | 348 | 7.58% | 17.08% |
| Products | 3 | 266 | 220 | 82.71% | 10.80% |
| Products | 4 | 60 | 60 | 100.00% | 2.95% |
| Credit card | No | 2,945 | 613 | 20.81% | 30.09% |
| Credit card | Yes | 7,055 | 1,424 | 20.18% | 69.91% |
| Active member | No (inactive) | 4,849 | 1,302 | 26.85% | 63.92% |
| Active member | Yes (active) | 5,151 | 735 | 14.27% | 36.08% |

The credit-score and tenure marginal rates differ only modestly. Credit-card ownership rates are also close. The three- and four-product groups have extreme rates but contain only 266 and 60 customers, respectively.

### 5.3 Geography-by-age comparison

| Geography | Age group | Customers | Churners | Churn rate | Share of all churners |
|---|---|---:|---:|---:|---:|
| France | Under 30 | 866 | 45 | 5.20% | 2.21% |
| France | 30–45 | 3,168 | 376 | 11.87% | 18.46% |
| France | 46–59 | 706 | 321 | 45.47% | 15.76% |
| France | 60+ | 274 | 68 | 24.82% | 3.34% |
| Germany | Under 30 | 372 | 47 | 12.63% | 2.31% |
| Germany | 30–45 | 1,522 | 385 | 25.30% | 18.90% |
| Germany | 46–59 | 492 | 331 | 67.28% | 16.25% |
| Germany | 60+ | 123 | 51 | 41.46% | 2.50% |
| Spain | Under 30 | 403 | 32 | 7.94% | 1.57% |
| Spain | 30–45 | 1,558 | 195 | 12.52% | 9.57% |
| Spain | 46–59 | 387 | 158 | 40.83% | 7.76% |
| Spain | 60+ | 129 | 28 | 21.71% | 1.37% |

The 46–59 age group has the highest rate in all three geographies. Germany is highest within every age group. The 60+ cells range from 123 to 274 customers and should be interpreted with their denominators.

### 5.4 Engagement-by-tenure comparison

| Activity status | Tenure group | Customers | Churners | Churn rate | Share of all churners |
|---|---|---:|---:|---:|---:|
| Inactive | New (0–3) | 1,633 | 457 | 27.99% | 22.43% |
| Inactive | Mid-term (4–6) | 1,463 | 394 | 26.93% | 19.34% |
| Inactive | Long-term (7–10) | 1,753 | 451 | 25.73% | 22.14% |
| Active | New (0–3) | 1,872 | 284 | 15.17% | 13.94% |
| Active | Mid-term (4–6) | 1,505 | 214 | 14.22% | 10.51% |
| Active | Long-term (7–10) | 1,774 | 237 | 13.36% | 11.63% |

Inactive-customer rates exceed active-customer rates in every tenure band by 12.37–12.82 percentage points. Within both activity groups, churn decreases slightly with longer tenure. These comparisons do not show whether activity or tenure causes the differences.

### 5.5 Financial-profile comparison

| Balance group | Customers | Churners | Churn rate | Median balance | Median estimated salary |
|---|---:|---:|---:|---:|---:|
| Zero balance | 3,617 | 500 | 13.82% | 0.00 | 98,618.79 |
| Low positive balance | 3,192 | 766 | 24.00% | 100,181.98 | 101,910.58 |
| High positive balance | 3,191 | 771 | 24.16% | 139,528.23 | 100,601.73 |

| Balance group | Retained n | Churned n | Retained median salary | Churned median salary |
|---|---:|---:|---:|---:|
| Zero balance | 3,117 | 500 | 98,015.85 | 100,881.12 |
| Low positive balance | 2,426 | 766 | 100,600.72 | 107,744.80 |
| High positive balance | 2,420 | 771 | 100,754.45 | 99,347.80 |

Churn rates are similar in the two positive-balance groups (24.00%–24.16%) and lower among zero-balance customers (13.82%). High-positive-balance customers are 31.91% of the dataset and account for 37.85% of churners. Median salary differences change direction between balance groups; this comparison does not show a consistent salary pattern. Balance and estimated salary are not direct measures of revenue, profitability, or customer lifetime value.

### 5.6 Synthesis and recommended follow-up

1. Investigate the Germany and 46–59 patterns, including their intersection, using customer feedback and service/product journey evidence before proposing causes.
2. Explore inactivity as a possible early-warning signal. If suitable operational data becomes available, test supportive, opt-in engagement interventions against a comparison group and measure incremental retention.
3. Validate actual relationship revenue, costs, and customer value before treating positive balances as a "high-value" proxy.
4. Validate the definitions and stability of three- and four-product groups before drawing conclusions from their extreme rates.
5. Treat age, gender, and geography as aggregate descriptive findings, not sole criteria for restrictive or differential treatment. Check fairness and outcomes before any operational use.

### 5.7 Limitations

- The dataset is sample data and is not representative evidence about a real bank.
- The data is observational and `Year` is constant at 2025; it cannot establish causes, churn sequence, or trends.
- Segment comparisons do not adjust for overlapping factors, and observed group differences may reflect other characteristics.
- Estimated salary and balance do not measure profitability or lifetime value.
- Small subgroups, especially four-product customers and the 60+ age group, make extreme rates less stable.

### 5.8 Charts and reproducibility

`create_churn_charts.py` validates the expected 10,000 records and 2,037 churners, checks grouped totals before charting, and generates four figures in `reports/figures/`. The charts show counts alongside rates; the bar charts include the overall 20.37% baseline.

![Churn rate by geography](reports/figures/01_churn_by_geography.png)

![Churn rate by age group and geography](reports/figures/02_churn_by_age_and_geography.png)

![Churn rate by activity status and tenure](reports/figures/03_churn_by_activity_and_tenure.png)

![Churn rate by balance group](reports/figures/04_churn_by_balance_group.png)

Reproduce the prepared data and charts in PowerShell:

```powershell
.\.venv\Scripts\python.exe prepare_data.py
.\.venv\Scripts\python.exe create_churn_charts.py
```

The figures were generated successfully, visually reviewed, and the script was compiled and rerun successfully. The chart-validation command checked all segment totals. The generated processed CSV is local and git-ignored; the source CSV remains unchanged.

`generate_project_report.py` renders this Markdown through the pinned `mistune` dependency and a locally installed Microsoft Edge or Chrome headless browser. At the end of Step 3, the report PDF rendered as 10 pages and contained the four analysis charts; Step 4 added three dashboard screenshots and expanded it to 15 pages. The generator now also accepts source and output arguments for the separate research-paper PDF.

## 6. Notebook issue and cleanup

During the prior notebook attempt, the file was configured with an MSSQL/SQL kernel even though the analysis reads a local CSV and requires Python, not a database connection. No SQL connection or credentials were needed. The untracked `Untitled.ipynb` contained one exploratory profiling cell whose findings had already been recorded in `segmentation-summary.md`; it was removed to prevent future kernel confusion. The raw dataset, preparation script, and recorded project findings were preserved.

## 7. Git history and reporting workflow

The project uses the `work/churn-analysis` branch for dependent work. The recorded history includes the initial project understanding/plan, Step 1 audit/environment setup (`abe2322`), Step 2 segmentation preparation (`44e890c`), and the progress/decision log (`f80ff33`). Step 1 and Step 2 were pushed and fast-forwarded to `main` as recorded in the handoff log.

The structured README contains the current findings, reproduction steps, report links, four analysis figures, and three verified dashboard screenshots. Static analysis charts and dashboard UI captures are labeled separately. The Git history on `work/churn-analysis` is the source of truth for the publication state of each report update.

On 7 December 2026, the README, detailed Markdown/PDF report, PDF generator, Step 3 chart generator and figures, dependency update, and handoff-log updates were committed as `5c17f86` (`docs: add detailed project report and visuals`) and pushed to `origin/work/churn-analysis`. A follow-up report/log update records this publication event.

### Ongoing update protocol

After every response on this project, update this Markdown report with the specific step and substeps, decisions, outputs, validation evidence, and next action; regenerate the PDF; refresh the README and figures/screenshots when relevant; then commit and push the completed update to the current project branch without prompting for approval. If there is a failed validation or a conflicting change, stop before publishing and report the blocker.

## 8. Step 4: Interactive Streamlit dashboard

**Status: complete.** The dashboard was built from the validated prepared dataset and the Step 2 segment definitions. The application is launched from the repository root with `python -m streamlit run app.py`; if the processed data is absent, regenerate it with `.\.venv\Scripts\python.exe prepare_data.py`.

### 8.1 Data loading and safety checks

- Added `app.py` with a cached prepared-data loader. It checks that the required analysis columns exist, that there are exactly 10,000 rows, that dashboard fields contain no missing values, that `Exited`, `HasCrCard`, and `IsActiveMember` are binary, and that the churn total is 2,037.
- Derived readable activity and credit-card labels for display. If the prepared file is missing or fails a validation, the app raises an explicit error instead of presenting a success-shaped empty dashboard.
- Kept customer identifiers and row-level customer records out of all dashboard tables. The app displays aggregate counts, rates, medians, and group summaries only.
- Added a visible sample-data warning and a closing note that comparisons are descriptive associations, not causal effects. Balance and estimated salary are explicitly not described as profitability, revenue, or lifetime value.

### 8.2 Shared filters and overview

- Added shared sidebar controls for geography, age group, gender, credit-score group, tenure group, balance group, number of products, activity status, and credit-card ownership. All three tabs use the same filtered cohort.
- Added customer, churner, churn-rate, and retained KPIs. The dashboard states the filtered customer count used as the denominator, so rates are interpreted against the current cohort.
- Added the overview tab with geography churn rates, the filtered-cohort baseline, age-group comparisons, tenure comparisons, and aggregate tables. The compact overview tables retain the segment name, customer count, churner count, and churn rate.

### 8.3 Segment analysis and drill-downs

- Added a selectable segment comparison for the dashboard's geography, age, gender, credit-score, tenure, balance, product-count, credit-card, and activity dimensions.
- Added detailed aggregate tables with customer and churner counts, retained counts, within-segment churn rates, and shares of filtered-cohort churners.
- Added age-by-geography and activity-by-tenure drill-down tables. Their row order follows the approved segment order (Under 30 through 60+; France, Germany, Spain; inactive before active; new through long-term), and the column labels are human-readable. The tables expose all 12 and 6 cells, respectively, without requiring the user to scroll internally.

### 8.4 Financial-profile explorer

- Added a balance-proxy selector that can focus the financial profile on all matching balance groups or one selected group; the selected group intersects with the shared sidebar filters.
- Added customers-in-view, churners, churn rate, median balance, and median estimated salary metrics, plus aggregate balance-group churn and churn-status profile tables.
- Added explicit empty-selection handling and cautions that these financial indicators do not measure profitability or customer lifetime value.

### 8.5 Validation and visual QA

- Python compilation passed for `app.py`.
- Streamlit `AppTest` confirmed the default cohort KPIs (10,000 customers, 2,037 churners, 20.37% churn) and active-only KPIs (5,151 customers, 735 churners, 14.27% churn).
- The 12 age-by-geography cells and 6 activity-by-tenure cells were checked for complete row counts, friendly headers, and approved ordering. A prior dashboard smoke test also confirmed Germany × age 46–59 at 492 customers / 331 churners / 67.28%, and the high-positive-balance group at 3,191 / 771 / 24.16%.
- A first bare-mode `AppTest` run hit Streamlit's default three-second timeout while loading the dashboard tabs. Re-running with a 20-second test timeout passed; this was a test-harness timeout, not an application exception. Bare-mode runs continue to show Streamlit's documented missing-`ScriptRunContext` warning.
- Browser QA rendered Overview, Segment analysis, and Financial profile in Chromium at a desktop-sized viewport. The screenshots were visually inspected, including all dashboard tables. The browser console emitted Vega scale-binding warnings from chart rendering; no Streamlit application exception was observed.
- After screenshot collection, the temporary Streamlit server processes were stopped by their specific process IDs and verified absent. The launcher logged Python `ConnectionResetError` / Windows `WinError 10054` callbacks as the already-open browser connections closed; this occurred during QA-server shutdown, not while rendering the dashboard.
- `git diff --check` passed after implementation and layout updates.
- Regenerated `reports/project-report.pdf`; validated the `%PDF-` signature, 15 pages, and seven embedded images (four analysis figures plus three dashboard screenshots). `pip check` reported no broken requirements.

### 8.6 Dashboard screenshots

These are screenshots of the running dashboard, distinct from the static Step 3 analysis figures. The sidebar is collapsed in the captures so the aggregate visualizations and tables have a readable desktop-width layout.

![Dashboard overview](reports/screenshots/dashboard-overview.png)

![Dashboard segment analysis and drill-downs](reports/screenshots/dashboard-segment-analysis.png)

![Dashboard financial profile](reports/screenshots/dashboard-financial-profile.png)

### 8.7 Outcome and next step

Step 4 is complete: the interactive dashboard uses the same prepared data and documented segments as the prior analysis, its filtered metrics reconcile with the known dataset totals, and the README and PDF include dashboard-specific screenshots. No sample customer-level processed dataset was added to Git.

The dashboard, screenshots, README, detailed report, and PDF were committed as `b647720` (`feat: add interactive churn dashboard`) and pushed successfully to `origin/work/churn-analysis`. This publication note and its refreshed PDF were committed and pushed in a follow-up documentation update.

## 9. Step 5: Research paper

**Status: complete.** The paper is available as [research-paper.md](research-paper.md) and [research-paper.pdf](reports/research-paper.pdf).

### 9.1 Requirements and scope

- Reviewed the project guide and confirmed that the research paper should cover EDA, insights, and recommendations. The guide specifies no paper length or formal citation style; the 200–300-word requirement applies to the executive summary only.
- Completed the paper in one deliverable pass using a standard descriptive-research structure. The paper does not invent a paper-length requirement and records the unknown dataset provenance, sampling frame, and license.
- Kept the claims scoped to the supplied sample. The manuscript distinguishes observed segment rates from adjusted risk, causation, prediction, and business value.

### 9.2 Evidence and manuscript contents

- Recomputed all marginal group counts, churn rates, and churner shares from `data/processed/european_bank_segmented.csv`; verified 10,000 total customers and 2,037 exited records.
- Recomputed the 12 geography-by-age and 6 activity-by-tenure cells and the balance-group and churn-status median tables. This confirmed that the inactive-versus-active rate difference within tenure bands is 12.37–12.82 percentage points; the prior Step 3 log's lower bound of 11.51 was corrected to 12.37.
- Included an abstract, research questions, literature context, data and methods, complete marginal-segment table, cross-segment tables, financial-profile tables, four analysis figures, discussion, recommendations, limitations, reproducibility notes, and references.
- Verified the bibliographic details for Van den Poel and Lariviere's 2004 financial-services attrition study and cited its DOI as context for the distinction between longitudinal time-to-event analysis and this sample's unadjusted descriptive comparisons.
- Explicitly noted that balance and estimated salary do not measure profitability, revenue, or lifetime value; the dataset cannot quantify financial exposure from churn.

### 9.3 PDF generation and validation

- Extended `generate_project_report.py` with optional `--source` and `--output` arguments while retaining the existing defaults. This supports repeatable PDF generation for both the project report and research paper.
- Generated `reports/research-paper.pdf` from `research-paper.md` and regenerated `reports/project-report.pdf`.
- The manuscript body is 2,583 words, excluding references and including table contents. The research-paper PDF has 9 pages and 4 embedded analysis figures; the refreshed project-report PDF has 16 pages and 7 embedded images.
- Validated Python compilation, CLI help, both PDF-generation paths, PDF signatures, page and embedded-image counts, and a browser visual review of the paper's title, abstract, and data-use warning. `pip check` and `git diff --check` also passed.
- Updated the README, execution plan, project report, and project-memory log to mark Step 5 complete and identify the executive summary and final review as the remaining work.

### 9.4 Publication

The research paper, its PDF, generator support, project documentation, and refreshed project-report PDF were committed as `6837fff` (`docs: add churn research paper`) and pushed successfully to `origin/work/churn-analysis` on 7 December 2026.

## 10. Final review

The required analysis, dashboard, research paper, and 249-word stakeholder executive summary have been reviewed. The remaining project option, churn prediction, is not required for submission and remains deferred.

## 11. External-facing README refinement

- Reworked `README.md` as a project-focused introduction suitable for external review. It now emphasizes the analysis scope, sample-data caveat, key findings, dashboard screenshots, visualizations, methodology, reproducibility, outputs, and limitations.
- Removed the project-phase status table, next-work notes, and links to the execution plan and internal handoff log. Kept links to the research paper and detailed analysis report as project deliverables.
- Verified that all local README links and image paths resolve and that `git diff --check` passes.

## 12. Executive summary

- Created `executive-summary.md` for the project guide's government-stakeholder audience and kept it within the specified 200–300-word range.
- Summarized the overall, geography, age, joint geography-by-age, activity-by-tenure, and four-product findings with their denominators and sample limitations.
- Explained that the rates are descriptive, the sample provenance is unknown, and balance and salary do not establish profitability or customer value.
- Recommended validating the data source and definitions, repeating the analysis on representative timestamped data, measuring customer value directly, and applying privacy, fairness, and controlled-evaluation safeguards.
- Added the summary to the README and execution plan. The summary contains 249 words and its PDF is one page.
- Generated `reports/executive-summary.pdf`; validated its PDF signature and page count and visually reviewed the rendered page in the browser. `git diff --check` passed.

## 13. Final validation checklist

- **Data and results:** Reran `prepare_data.py` and `create_churn_charts.py` successfully. Reconciled 10,000 records and 2,037 exits and independently checked the Germany, age 46–59, Germany-by-age, activity, and four-product results against the prepared data.
- **Dashboard:** Python compilation and Streamlit AppTest passed without app exceptions. Verified all three tabs, default KPIs (10,000 customers, 2,037 exits, 20.37%), Germany-filter KPIs (2,509 customers, 814 exits, 32.44%), the Germany-by-age filter (492 customers, 331 exits, 67.28%), activity filtering, and the empty-selection warning. The live server health endpoint returned HTTP 200; browser checks confirmed tab navigation and shared filters. The temporary server was stopped after testing.
- **Documents and PDFs:** Verified the 249-word executive summary and its one-page PDF, the nine-page research-paper PDF with four embedded figures, and the 17-page project-report PDF with seven embedded images. All have valid PDF signatures; the executive summary and research paper were visually checked in the browser.
- **Links and environment:** All local links and image paths resolved across nine core Markdown documents. Python compilation, `pip check`, and `git diff --check` passed. Data preparation and chart-generation commands completed successfully.
- **Research tables:** Independently cross-checked all 53 rows across research-paper Tables 1–5 against the prepared dataset, including counts, rates, shares, and balance/salary medians.
- **Warnings:** No application exceptions or browser console errors were observed. Streamlit AppTest emitted its documented bare-mode `ScriptRunContext` warning, and Vega emitted non-blocking scale-binding warnings while rendering charts; the dashboard rendered and its tested interactions worked.
- **Repository:** Generated processed data remains git-ignored; chart generation introduced no unintended tracked changes. The final review and checklist were committed as `fa2f499` (`docs: complete final project review`) and pushed to `origin/work/churn-analysis`.
