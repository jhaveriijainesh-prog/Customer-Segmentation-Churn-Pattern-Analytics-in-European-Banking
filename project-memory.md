# Project Memory and Progress Log

This is the ongoing project handoff log. Update it at the end of each project step with decisions, changes, validation, Git status, and the next step.

## Project overview

- **Title:** Customer Segmentation & Churn Pattern Analytics in European Banking
- **Goal:** Analyze customer churn across geography, age, tenure, activity, products, and financial profile; communicate useful findings for retention planning.
- **Initial scope:** Descriptive analysis, segmentation, Streamlit dashboard, research paper, and executive summary. Churn prediction is optional and deferred until the required work is complete.
- **Executive summary:** Confirmed length is 200–300 words. The research-paper length and submission rubric are pending.
- **Timeline:** The desired working target is two weeks from November 29, 2026 (December 13, 2026). The formal deadline was described as January 2027; exact date is unknown.

## Project files

- [Project guide](./European_Banking_Churn_Project_Guide.md)
- [Dataset](./European_Bank.csv)
- [Project understanding](./project-understanding.md)
- [Execution plan](./execution-plan.md)
- [Data audit](./data-audit.md)
- [Dependency manifest](./requirements.txt)

The project PDF is also in the repository.

## Decisions and working agreements

- Use Python for analysis, pandas for tabular work, JupyterLab for exploration, and Streamlit for the dashboard.
- Keep the raw CSV unchanged. Exclude `CustomerId` and `Surname` as analytical features.
- `Year` is 2025 for every row, so it has no temporal variation. Treat it as source metadata and exclude it from segment comparisons unless its meaning is clarified.
- Use non-overlapping age groups: under 30, 30–45, 46–59, and 60+. Choose credit-score and tenure boundaries after inspecting their distributions. For balance, separate zero-balance customers from positive-balance customers before considering further groups.
- Customer dataset was confirmed by the user to be sample data, not actual customer data; it and the project PDF were pushed to the private project repository.
- Reuse a working branch for dependent steps; use separate branches for independent work streams.
- Any failed validation blocks merging. No overrides.
- Update this log at the end of every step.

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

## Current status and next step

**Step 1 — Setup and data audit: complete.**

Next, proceed to data preparation and segmentation: define the analysis dataframe without identifier fields, inspect credit-score and tenure distributions, finalize group boundaries, and verify that resulting segments have useful sample sizes. Record the decisions and validation in this file when that step is complete.
