# Project Understanding

## Project
**Customer Segmentation & Churn Pattern Analytics in European Banking**

## Purpose
This project analyzes which customer groups are more likely to leave a European bank and how churn varies by geography, age, tenure, activity, products, and financial profile. The aim is to provide clear, evidence-based findings that can help stakeholders consider more targeted customer-retention strategies.

## Main question
How does customer churn differ across customer segments, and where is churn most concentrated?

## Scope
The core work is descriptive analysis: validate and prepare the data, calculate churn metrics, compare customer segments, summarize findings, and present them through a Streamlit dashboard and written deliverables. The guide requests an EDA/research paper and an executive summary for government stakeholders. Churn prediction is not part of the initial scope; it may be considered later if the required work is complete and time permits.

## Dataset
The supplied [European_Bank.csv](./European_Bank.csv) contains 10,000 customer records. A preliminary count found 2,037 customers marked as exited, equivalent to a 20.37% churn rate. This result must be verified after data validation. The CSV includes a `Year` field not described in the [project guide](./European_Banking_Churn_Project_Guide.md); its meaning should be checked before deciding whether to use it.

## Deliverables
- A validated, documented churn and segmentation analysis.
- A Streamlit dashboard with filters and drill-down views.
- A research paper covering the analysis, insights, recommendations, and limitations.
- An executive summary of 200–300 words.

## Working assumptions and pending items
Use Python for analysis, with pandas and Jupyter as the recommended workflow and Streamlit for the dashboard. Define segment boundaries after inspecting the data and document them. The target is to finish the core project in two weeks; the stated formal deadline is January 2027, but its exact date and the submission rubric will be confirmed later.
