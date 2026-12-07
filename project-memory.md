# Project Memory and Progress Log

This is the ongoing project handoff log. Update it at the end of each project step with decisions, changes, validation, Git status, and the next step.

## Project overview

- **Title:** Customer Segmentation & Churn Pattern Analytics in European Banking
- **Goal:** Analyze customer churn across geography, age, tenure, activity, products, and financial profile; communicate useful findings for retention planning.
- **Initial scope:** Descriptive analysis, segmentation, Streamlit dashboard, research paper, and executive summary. Churn prediction is optional and deferred until the required work is complete.
- **Executive summary:** Confirmed length is 200–300 words. The research paper is complete; the project guide does not state its length or a formal citation rubric, so confirm any course-specific requirements if they become available.
- **Timeline:** The desired working target is two weeks from November 29, 2026 (December 13, 2026). The formal deadline was described as January 2027; exact date is unknown.

## Project files

- [Project guide](./European_Banking_Churn_Project_Guide.md)
- [Dataset](./European_Bank.csv)
- [Project understanding](./project-understanding.md)
- [Execution plan](./execution-plan.md)
- [Data audit](./data-audit.md)
- [Segmentation summary](./segmentation-summary.md)
- [Data preparation script](./prepare_data.py)
- [Chart generation script](./create_churn_charts.py)
- [Detailed Markdown report](./project-report.md)
- [PDF project report](./reports/project-report.pdf)
- [PDF generation script](./generate_project_report.py)
- [Dependency manifest](./requirements.txt)
- [README with findings, figures, and dashboard screenshots](./README.md)
- [Interactive dashboard](./app.py)
- [Dashboard screenshots](./reports/screenshots/)
- [Research paper (Markdown)](./research-paper.md)
- [Research paper (PDF)](./reports/research-paper.pdf)

The project PDF is also in the repository.

## Decisions and working agreements

- Use Python for analysis, pandas for tabular work, JupyterLab for exploration, and Streamlit for the dashboard.
- Keep the raw CSV unchanged. Exclude `CustomerId` and `Surname` as analytical features.
- `Year` is 2025 for every row, so it has no temporal variation. Treat it as source metadata and exclude it from segment comparisons unless its meaning is clarified.
- Use non-overlapping age groups: under 30, 30–45, 46–59, and 60+. Step 2 finalized credit-score, tenure, and balance boundaries after inspecting distributions. For balance, zero-balance customers are a distinct group.
- **Step 2 segment cutoffs approved by the user:** credit score low <=607, medium 608-696, high >=697; tenure new 0-3, mid-term 4-6, long-term 7-10; balance zero, low positive >0 through 119,839.69, high positive >119,839.69. These boundaries were selected without using the churn outcome.
- Customer dataset was confirmed by the user to be sample data, not actual customer data; it and the project PDF were pushed to the private project repository.
- Reuse a working branch for dependent steps; use separate branches for independent work streams.
- Any failed validation blocks merging. No overrides.
- Update this log at the end of every step.
- **Per user instruction (2026-12-07):** after every response on this project, update the detailed Markdown report with completed steps/substeps, decisions, results, and validation; regenerate the PDF; refresh the README and include relevant screenshots/figures; commit and push completed updates to the current project branch without asking. Do not label analysis figures as dashboard UI screenshots; add UI screenshots only after the dashboard exists and is validated.

## Dataset findings

The CSV contains 10,000 rows and 14 columns. The initial and repeat audits found:

- No missing values or malformed rows.
- All 10,000 `CustomerId` values are unique.
- `Exited`, `HasCrCard`, and `IsActiveMember` contain only 0 and 1.
- Geography values are France, Germany, and Spain; gender values are Female and Male.
- There are 2,037 exited customers and 7,963 retained customers, for a preliminary churn rate of **20.37%**.
- Observed ranges: credit score 350–850; age 18–92; tenure 0–10; balance 0–250,898.09; products 1–4; estimated salary 11.58–199,992.48.
- `Year` has one distinct value: 2025.

## Git and validation history

- Git was initialized in the project folder and `origin` was set to the project GitHub repository.
- The project guide, planning documents, sample CSV, and PDF were pushed to `main`.
- Current working branch: `work/churn-analysis`.
- **Step 1 completed:** Python 3.14.7 virtual environment created at `.venv`; dependencies pinned in `requirements.txt`; environment/cache paths ignored by `.gitignore`; audit results recorded in `data-audit.md`.
- Validation passed: dependency check (`pip check`), dataset assertions, `git diff --check`, and confirmation that `.venv` is ignored.
- The raw CSV was not modified.
- Step 1 commit `abe2322` was fast-forward merged to `main` and pushed. At the end of Step 1, both `main` and `work/churn-analysis` pointed to that commit, and the working tree was clean.
- No permanent automated audit/test script has been added; the dataset assertions were run directly in the virtual environment.
- **Step 2 completed:** added `prepare_data.py` to create the analysis-ready dataset, retaining `CustomerId` as a key and excluding `Surname` and constant `Year`; added `data/processed/` to `.gitignore` so generated row-level output stays local.
- Step 2 validation passed: generated 10,000 rows, all customer keys unique, all four segment assignments populated, no `Surname` or `Year` in the output, and exact segment counts independently matched. The generated dataset is `data/processed/european_bank_segmented.csv` and is ignored by Git.
- Boundary edge checks passed for the exact age, credit-score, tenure, and balance thresholds, confirming values on cutoffs are assigned to the documented groups.
- Step 2 group counts: age Under 30 1,641; 30-45 6,248; 46-59 1,585; 60+ 526. Credit score Low 3,320; Medium 3,415; High 3,265. Tenure New 3,505; Mid-term 2,968; Long-term 3,527. Balance Zero 3,617; Low positive 3,192; High positive 3,191.
- On 7 December 2026, the detailed Step 1–3 report, PDF, structured README, chart generator and figures, report generator, and Mistune requirement were committed as `5c17f86` and pushed to `origin/work/churn-analysis`.
- **Step 3 initial churn comparisons completed:** ran the segment tables from `data/processed/european_bank_segmented.csv` using `.venv\Scripts\python.exe`; all row and churner totals reconciled to 10,000 and 2,037 for every dimension.
- Overall results: 2,037 churners, 7,963 retained customers, and 20.37% churn.
- Segment results (customers / churners / within-segment churn rate / share of all churners):

| Dimension | Segment | Customers | Churners | Churn rate | Share of churners |
|---|---|---:|---:|---:|---:|
| Geography | France | 5,014 | 810 | 16.15% | 39.76% |
| Geography | Germany | 2,509 | 814 | 32.44% | 39.96% |
| Geography | Spain | 2,477 | 413 | 16.67% | 20.27% |
| Gender | Female | 4,543 | 1,139 | 25.07% | 55.92% |
| Gender | Male | 5,457 | 898 | 16.46% | 44.08% |
| Age | Under 30 | 1,641 | 124 | 7.56% | 6.09% |
| Age | 30-45 | 6,248 | 956 | 15.30% | 46.93% |
| Age | 46-59 | 1,585 | 810 | 51.10% | 39.76% |
| Age | 60+ | 526 | 147 | 27.95% | 7.22% |
| Credit score | Low | 3,320 | 713 | 21.48% | 35.00% |
| Credit score | Medium | 3,415 | 673 | 19.71% | 33.04% |
| Credit score | High | 3,265 | 651 | 19.94% | 31.96% |
| Tenure | New (0-3) | 3,505 | 741 | 21.14% | 36.38% |
| Tenure | Mid-term (4-6) | 2,968 | 608 | 20.49% | 29.85% |
| Tenure | Long-term (7-10) | 3,527 | 688 | 19.51% | 33.78% |
| Balance | Zero balance | 3,617 | 500 | 13.82% | 24.55% |
| Balance | Low positive balance | 3,192 | 766 | 24.00% | 37.60% |
| Balance | High positive balance | 3,191 | 771 | 24.16% | 37.85% |
| Products | 1 | 5,084 | 1,409 | 27.71% | 69.17% |
| Products | 2 | 4,590 | 348 | 7.58% | 17.08% |
| Products | 3 | 266 | 220 | 82.71% | 10.80% |
| Products | 4 | 60 | 60 | 100.00% | 2.95% |
| Credit card | No | 2,945 | 613 | 20.81% | 30.09% |
| Credit card | Yes | 7,055 | 1,424 | 20.18% | 69.91% |
| Active member | No | 4,849 | 1,302 | 26.85% | 63.92% |
| Active member | Yes | 5,151 | 735 | 14.27% | 36.08% |

- Initial descriptive signals to investigate, not causal conclusions: Germany's rate is 32.44%; ages 46-59 have a 51.10% rate; customers with three or four products have elevated rates but small groups (266 and 60); inactive customers have a 26.85% rate; positive-balance groups are near 24%.
- Removed the untracked `Untitled.ipynb`: it contained only exploratory profiling already documented in `segmentation-summary.md`, and its SQL-kernel metadata was misleading for this Python project. The Step 3 results above were freshly computed in the project Python environment without a database connection.
- **Step 3 geography-by-age comparison completed:** all 12 geography-age cells were calculated from the prepared dataset, and customer/churner totals reconciled to 10,000/2,037.

| Geography | Age group | Customers | Churners | Churn rate | Share of all churners |
|---|---|---:|---:|---:|---:|
| France | Under 30 | 866 | 45 | 5.20% | 2.21% |
| France | 30-45 | 3,168 | 376 | 11.87% | 18.46% |
| France | 46-59 | 706 | 321 | 45.47% | 15.76% |
| France | 60+ | 274 | 68 | 24.82% | 3.34% |
| Germany | Under 30 | 372 | 47 | 12.63% | 2.31% |
| Germany | 30-45 | 1,522 | 385 | 25.30% | 18.90% |
| Germany | 46-59 | 492 | 331 | 67.28% | 16.25% |
| Germany | 60+ | 123 | 51 | 41.46% | 2.50% |
| Spain | Under 30 | 403 | 32 | 7.94% | 1.57% |
| Spain | 30-45 | 1,558 | 195 | 12.52% | 9.57% |
| Spain | 46-59 | 387 | 158 | 40.83% | 7.76% |
| Spain | 60+ | 129 | 28 | 21.71% | 1.37% |

- Churn is highest for ages 46-59 in each geography: France 45.47%, Germany 67.28%, and Spain 40.83%. Germany has the highest rate within every age group. The 60+ cells (n=123-274) are smaller, so interpret those rates with their counts; these are descriptive associations, not causal effects.
- **Step 3 engagement-by-tenure comparison completed:** compared active-member status within each tenure band; all six cells reconcile to 10,000 customers and 2,037 churners.

| Activity status | Tenure group | Customers | Churners | Churn rate | Share of all churners |
|---|---|---:|---:|---:|---:|
| Inactive | New (0-3) | 1,633 | 457 | 27.99% | 22.43% |
| Inactive | Mid-term (4-6) | 1,463 | 394 | 26.93% | 19.34% |
| Inactive | Long-term (7-10) | 1,753 | 451 | 25.73% | 22.14% |
| Active | New (0-3) | 1,872 | 284 | 15.17% | 13.94% |
| Active | Mid-term (4-6) | 1,505 | 214 | 14.22% | 10.51% |
| Active | Long-term (7-10) | 1,774 | 237 | 13.36% | 11.63% |

- Inactive customers had higher churn than active customers in every tenure band; the difference ranges from 12.37 to 12.82 percentage points. Within both activity groups, churn decreases slightly with longer tenure. These descriptive associations do not establish that activity or tenure causes the difference.
- **Step 3 financial-profile comparison completed:** evaluated the approved balance groups and compared median estimated salary and balance for churned versus retained customers within each group. All groups reconcile to 10,000 customers and 2,037 churners.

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

- Churn rates are similar in the two positive-balance groups (24.00%-24.16%) and lower among zero-balance customers (13.82%). High-positive-balance customers are 31.91% of the dataset and account for 37.85% of churners (771 of 2,037).
- Median salary differences between churned and retained customers change direction across the balance groups, so this comparison does not show a consistent salary pattern. Balance and estimated salary are descriptive financial indicators, not direct measures of customer profitability or revenue; results are associations, not causes.

## Step 3 synthesis: findings and recommendations

### Evidence-based findings

- Germany has a 32.44% churn rate (814/2,509), higher than France (16.15%) and Spain (16.67%). The 46-59 group has the highest rate in every geography; the Germany × 46-59 cell is 67.28% (331/492). This pattern merits investigation, not an assumption about why customers leave.
- Inactivity has a consistent association with churn: 26.85% among inactive customers versus 14.27% among active customers. This gap remains in each tenure group. Marginal tenure rates are much closer (19.51%-21.14%), so tenure alone is a weaker descriptive signal here.
- Churn rates for positive-balance customers are about 24%, versus 13.82% for zero-balance customers. However, balance and estimated salary do not establish profitability or lifetime value, and salary differences between churned and retained customers are inconsistent across balance groups.
- The high churn rates for customers with three products (82.71%, n=266) and four products (100%, n=60) need validation and cautious treatment because these groups are small. The 60+ age group is also smaller (n=526).

### Recommended follow-up

1. For the sample analysis, prioritize a diagnostic review of the Germany and age 46-59 patterns, including the intersection, using customer feedback and service/product journey evidence before proposing causes.
2. Investigate inactivity as a possible early-warning signal. If real operational data becomes available, test supportive, opt-in engagement interventions against a comparison group and measure incremental retention rather than assuming activity itself prevents churn.
3. Before prioritizing positive-balance customers as "high value," validate actual relationship revenue, costs, and customer value measures. Do not use balance or estimated salary as a substitute.
4. Validate the definitions and stability of three- and four-product groups before drawing conclusions from their rates.
5. Treat age, gender, and geography results as aggregate descriptive findings, not as sole criteria for restrictive or differential customer treatment. Check fairness and outcomes before any operational use.

### Limitations

- The user confirmed this is sample data, not actual customer data; findings and recommendations are illustrative and cannot be generalized to a real bank without validation.
- The data is observational and has no useful time variation (`Year` is constant); these comparisons cannot establish causes, churn sequence, or trends.
- Segment comparisons do not adjust for overlapping factors, so observed differences may reflect other customer or product characteristics.
- Estimated salary and account balance are not measures of bank revenue, profitability, or customer lifetime value.
- Small subgroups, especially customers with four products and the 60+ age band, make extreme rates less stable.

## Step 3 charts

- Added `create_churn_charts.py` to reproducibly generate four PNG charts from the prepared dataset.
- Generated charts in `reports/figures/`: geography churn rate, age-by-geography churn heatmap, activity-by-tenure churn rates, and balance-group churn rates.
- Each chart shows counts alongside rates; applicable charts also show the 20.37% overall churn baseline. Labels clarify that counts are churners / customers and that the comparisons are descriptive.
- The script validates expected dataset size and churner count, and checks that every chart's grouped totals reconcile before saving.
- Ran the script successfully and visually reviewed all four generated images.
- Reproduce with `.\.venv\Scripts\python.exe create_churn_charts.py`.
- Added `project-report.md`, `generate_project_report.py`, and `reports/project-report.pdf` to document Steps 1–3 and create a repeatable, styled PDF. The report contains the prior audit, segment definitions, all Step 3 result tables, recommendations, limitations, and the four charts.
- Reworked `README.md` during Step 3 to show status, key findings, segment definitions, reproduction commands, report links, and all four analytical figures. At that stage, dashboard UI screenshots were pending the dashboard phase; Step 4 added and verified them.
- Added `mistune==3.4.0` as a direct requirement for Markdown-to-HTML report rendering; the PDF script uses the installed Edge/Chrome headless print-to-PDF workflow.
- Verification passed: `py_compile` for both Python scripts, `pip check`, `git diff --check`, successful PDF generation, PDF signature check, 10-page count, and four embedded chart images. The PDF was visually inspected in the browser.

## Step 4 dashboard log — 7 December 2026

### Implementation and decisions

- Added `app.py` as the Streamlit dashboard entry point, loading the existing ignored prepared dataset from `data/processed/european_bank_segmented.csv`.
- Added explicit input checks for required fields, 10,000 rows, 2,037 churners, binary outcome/activity/card flags, and missing values in the dashboard fields.
- Added shared filters for geography, age, gender, credit-score group, tenure, balance group, product count, activity, and credit-card ownership. Filtered rates use the filtered customer count as their denominator.
- Implemented Overview, Segment analysis, and Financial profile tabs. All tables are aggregate-only; no customer IDs or row-level records are displayed.
- Kept a visible sample-data disclaimer and descriptive/non-causal caveats. Balance and estimated salary are not described as profitability, revenue, or lifetime value.
- After visual review, reduced overview table columns to the decision-useful segment/customer/churner/rate fields. Ordered the age-by-geography and activity-by-tenure drill-downs using the approved segment order, gave them human-readable headers, and expanded the age/geography table so all 12 cells are visible.
- Captured and visually checked three UI screenshots in `reports/screenshots/`, distinct from the Step 3 analysis charts.
- Updated the README and detailed report to include the UI screenshots and dashboard launch instructions; regenerated the 15-page PDF with all seven images embedded (four analysis figures plus three dashboard screenshots).

### Validation results

- `py_compile` passed for `app.py`; `git diff --check` passed.
- `AppTest` default KPIs: 10,000 customers, 2,037 churners, 20.37% churn.
- `AppTest` active-only KPIs: 5,151 customers, 735 churners, 14.27% churn.
- Verified 12 age-by-geography and 6 activity-by-tenure cells, with complete cell counts, readable headers, and expected ordering.
- Earlier dashboard smoke checks confirmed Germany × age 46–59 at 492 / 331 / 67.28%, high-positive-balance at 3,191 / 771 / 24.16%, and financial-profile behavior for filtered/unfiltered balance selections.
- The initial bare-mode `AppTest` call exceeded its default 3-second timeout while loading the dashboard; re-running with a 20-second timeout passed. Streamlit emitted its bare-mode missing-`ScriptRunContext` warning. Browser QA rendered all three tabs without an app exception; the chart renderer emitted Vega scale-binding warnings.
- Stopped the temporary QA Streamlit server by its specific process IDs and verified no matching server remained. Its launcher logged `ConnectionResetError` / `WinError 10054` callbacks while browser connections closed during shutdown.
- `pip check` found no broken requirements; the regenerated PDF has a valid signature and 15 pages; `git diff --check` passes.
- Published dashboard implementation, three screenshots, README, detailed report, and PDF as commit `b647720` (`feat: add interactive churn dashboard`); push to `origin/work/churn-analysis` succeeded. The publication details and refreshed PDF were committed and pushed in a follow-up documentation update.

### Status after Step 4

**Step 1 — Setup and data audit: complete.**

**Step 2 — Prepare analysis data and define segments: complete.**

**Step 3 — Segment comparisons, synthesis, and charts: complete.**

**Step 4 — Interactive Streamlit dashboard: complete.**

At the end of Step 4, the research paper was next. It is now complete; see the Step 5 record below.

## Step 5 research-paper log — 7 December 2026

### Requirements and decisions

- Reviewed the project guide's research-paper deliverable: EDA, insights, and recommendations. The guide specifies no paper length or formal citation style; the 200–300-word constraint belongs to the executive summary.
- Completed a full descriptive manuscript using author-date citations and clear data provenance, causal, and financial-value limitations rather than inventing a paper-length requirement.
- Verified the bibliographic record and DOI for Van den Poel and Lariviere (2004), a longitudinal financial-services attrition study, and used it only to contextualize the methodological difference from this sample's unadjusted descriptive comparisons.

### Analysis and manuscript

- Recomputed marginal segment, geography-by-age, activity-by-tenure, balance-group, and salary-by-exit tables from the prepared dataset. All totals reconcile to 10,000 customers and 2,037 exited records.
- Corrected the inactive-versus-active rate difference within tenure bands from the previous log's 11.51–12.82 percentage-point range to 12.37–12.82 based on the displayed group rates.
- Created `research-paper.md` with an abstract, research questions, literature context, data and methods, complete marginal table, joint and financial tables, four analysis figures, discussion, recommendations, limitations, reproducibility information, and references.
- No revenue, cost-to-serve, or customer-lifetime-value variable exists; the paper does not claim to quantify financial exposure or identify actual high-value customers.

### PDF generation and validation

- Extended `generate_project_report.py` with optional `--source` and `--output` arguments while preserving its existing defaults, enabling reproducible generation of the research-paper PDF.
- Added `reports/research-paper.pdf`; refreshed the project report and project-report PDF, README, execution plan, and progress log.
- The manuscript body is 2,583 words, excluding references and including table contents. The research-paper PDF is 9 pages with 4 embedded figures; the refreshed project-report PDF is 16 pages with 7 embedded images.
- Validation passed: generator compilation and CLI help, custom-source and default PDF generation, PDF signatures and page/image counts, browser visual review, `pip check`, local Markdown link checks, and `git diff --check`.
- Published as `6837fff` (`docs: add churn research paper`) and pushed to `origin/work/churn-analysis` on 7 December 2026.

### Status at Step 5 completion

At this milestone, Steps 1–5 were complete and the executive summary and final review remained. Both are now complete; their work and verification are recorded in the subsequent log entries. Churn prediction remains optional and deferred.

## README presentation update — 7 December 2026

- Reworked `README.md` for external, HR-facing review: it focuses on the project purpose, dataset scope, findings, dashboard and analysis visuals, methodology, reproduction instructions, outputs, and limitations.
- Removed the phase-status table, next-work notes, execution-plan link, and internal handoff-log link. Kept project deliverables and analytical context.
- Verified all local README links and image paths and passed `git diff --check`.

## Executive summary update — 7 December 2026

- Drafted `executive-summary.md` for government stakeholders, grounded in the verified descriptive results and explicit sample limitations.
- Included the overall churn rate, regional and age comparisons, the joint Germany-by-age 46–59 rate, the activity difference across tenure bands, and the anomalous four-product subgroup.
- Clarified that the findings are not causal or representative, and that balance and estimated salary cannot measure revenue or customer lifetime value.
- Added recommendations on data validation, representative longitudinal analysis, customer-value measurement, and privacy/fairness safeguards.
- Added links in the README and updated the execution plan. The summary contains 249 words; its PDF is one page.
- Generated `reports/executive-summary.pdf`, verified the PDF signature and page count, visually reviewed it in the browser, and passed `git diff --check`.

## Final review — 7 December 2026

- Reran data preparation and chart generation; confirmed 10,000 records and 2,037 exits and cross-checked core reported rates against the prepared data.
- Passed Python compilation, `pip check`, and `git diff --check`. Confirmed README/document links, summary word count, and signatures, page counts, and embedded-image counts for all three PDFs (summary 1 page, paper 9 pages/4 figures, project report 17 pages/7 images).
- Independently cross-checked all 53 data rows across research-paper Tables 1–5.
- Passed Streamlit AppTest for the default cohort, geography/age/activity filters, expected KPI values, all three tabs, and the empty-filter warning. No app exceptions occurred.
- Started a temporary local dashboard server; its health endpoint returned HTTP 200. Browser navigation across tabs and the shared Germany filter worked. Stopped the server after verification.
- No application exceptions or browser console errors were observed. AppTest emitted a bare-mode `ScriptRunContext` warning and Vega emitted non-blocking scale-binding warnings during chart rendering.
- Final required deliverables are complete; churn prediction remains optional and deferred.
- Published the final review as `fa2f499` (`docs: complete final project review`) to `origin/work/churn-analysis`; the publication record and refreshed report PDF are included in the follow-up update.
