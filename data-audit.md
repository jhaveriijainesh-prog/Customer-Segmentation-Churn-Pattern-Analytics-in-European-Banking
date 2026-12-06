# Dataset Audit

## Dataset

Source: [European_Bank.csv](./European_Bank.csv)

The raw CSV is retained unchanged. The checks below were run locally and do not print customer-level records.

## Structural checks

- Records: 10,000
- Columns: 14
- Malformed rows: 0
- Missing values: 0
- Unique `CustomerId` values: 10,000
- Duplicate `CustomerId` values: 0

## Value checks

- `Exited`: only 0 and 1; 7,963 retained and 2,037 exited.
- `HasCrCard`: only 0 and 1.
- `IsActiveMember`: only 0 and 1.
- `Geography`: France, Germany, Spain only.
- `Gender`: Female, Male only.
- Observed ranges: credit score 350–850; age 18–92; tenure 0–10; balance 0–250,898.09; products 1–4; estimated salary 11.58–199,992.48.

## Findings and handling

- The preliminary churn rate is 2,037 / 10,000 = **20.37%**. Recalculate it after any data preparation before using it in final deliverables.
- `Year` is 2025 for every record. It has no variation for temporal analysis; retain it as source metadata and exclude it from segment comparisons unless its meaning is clarified.
- `CustomerId` is a unique identifier and `Surname` is identifying text. Do not use either as an analytical feature. Keep the original file unchanged and exclude these fields in the analysis dataframe.
- No cleaning of the raw values was indicated by these checks. Validate ranges and categories again when loading the data in the analysis workflow.

## Scope and limitations

This is a structural and basic value audit, not a check of the data's source provenance or a guarantee that every value is factually accurate. The approved segment definitions and assignment counts are documented in [segmentation-summary.md](./segmentation-summary.md).
