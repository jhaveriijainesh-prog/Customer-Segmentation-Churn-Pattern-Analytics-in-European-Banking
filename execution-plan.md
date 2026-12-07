# Project Execution Plan

## Goal and timeline
Complete the required descriptive analysis, Streamlit dashboard, research paper, and 200–300-word executive summary within two weeks. Starting November 29, 2026, the two-week target is December 13, 2026. The formal deadline is January 2027; confirm the exact date and rubric when available.

## Recommended tools
- Python and pandas for data validation and analysis.
- Jupyter Notebook for exploratory analysis and chart iteration.
- Matplotlib and/or Seaborn for exploratory visualizations.
- Streamlit for the interactive dashboard.
- Git for version control, if available in the project setup.

## Sequential work plan

### Days 1–2: Set up and audit the data
1. Review the project guide and confirm the expected deliverables.
2. Set up the Python environment and organize analysis, dashboard, and report files.
3. Load `European_Bank.csv` and confirm its dimensions, column names, data types, and target field (`Exited`).
4. Check for missing values, duplicate `CustomerId` values, invalid categories, out-of-range numeric values, and inconsistent binary fields.
5. Investigate the undocumented `Year` column. Record its meaning and decide whether it belongs in the analysis.
6. Recalculate the overall churn rate after validation; the preliminary count is 2,037 exited customers out of 10,000 (20.37%).

**Output:** A short data-quality summary and a clean analysis dataset.

### Days 3–4: Prepare fields and define segments
1. Exclude identifiers such as `CustomerId` and `Surname` from analytical comparisons.
2. Create and document non-overlapping age groups: under 30, 30–45, 46–59, and 60+.
3. Inspect the actual credit-score and tenure distributions before choosing boundaries.
4. For balance, separate zero-balance customers from positive-balance customers; consider splitting positive balances using the observed distribution.
5. Check segment sizes and adjust any boundaries that create groups too small for meaningful comparisons.

**Output:** Reproducible segmentation rules applied consistently across the analysis.

### Days 5–7: Analyze churn patterns
1. Calculate overall churn and compare churned versus retained customers.
2. Calculate segment churn rates and churned-customer counts by geography, age, gender, credit score, tenure, balance, product count, card ownership, and activity.
3. Examine geography–age patterns, engagement and tenure patterns, and higher-balance churn.
4. Show both rates and counts; avoid over-interpreting small segments.
5. Treat observed relationships as associations, not causes. Balance and salary are not direct measures of customer profitability.
6. Summarize the strongest findings and evidence-based retention recommendations.

**Output:** Validated tables, charts, findings, and limitations for the dashboard and reports.

### Days 8–10: Build the Streamlit dashboard
1. Add an overall churn summary.
2. Add geography-wise churn comparisons.
3. Add age and tenure comparisons.
4. Add a high-value-customer explorer based on clearly stated financial proxies.
5. Add segment filters and drill-downs; display segment counts alongside churn rates.
6. Verify that dashboard values respond correctly to filters and match the analysis outputs.

**Output:** A working dashboard covering the guide’s required modules.

### Days 11–12: Write the research paper
**Status: Complete.** The guide specifies the paper's EDA, insights, and recommendations scope but does not state a paper length or formal citation rubric. The completed manuscript uses a descriptive structure, transparent limitations, and author-date citations.

1. Describe the project question, dataset, validation, and segmentation approach.
2. Present the main analysis with relevant charts and tables.
3. Explain findings, recommendations, and limitations without claiming causation.
4. Review the available rubric when received and revise the paper to meet its requirements.

**Output:** Completed Markdown research paper and reproducible PDF in `research-paper.md` and `reports/research-paper.pdf`.

### Days 13–14: Prepare the executive summary and final review
**Status: Complete.**

1. Completed the stakeholder-facing executive summary in 200–300 words and checked it against the analysis.
2. Tested dashboard tabs, shared filters, KPI calculations, and the empty-filter state.
3. Rechecked key analysis totals, deliverable PDFs, local document links, dependencies, and reproducibility commands.
4. Completed the final submission checklist in the project report.

**Output:** Final dashboard and research paper, `executive-summary.md` with `reports/executive-summary.pdf`, and completed final-review checklist. Churn prediction remains an optional follow-up and is not required for this submission.

## Later optional task
If the core deliverables are complete and time permits, add churn prediction as a separate follow-up. It is not required for the initial project scope.

## Pending confirmations
- Exact January 2027 submission date.
- Any external course-specific rubric or report-format requirements not stated in the supplied guide.
- Whether an external course-specific paper length applies; the supplied guide does not specify one.
