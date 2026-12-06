# Customer Segmentation Summary

## Preparation

The original [European_Bank.csv](./European_Bank.csv) was not modified. The reusable preparation script is [prepare_data.py](./prepare_data.py). It retains `CustomerId` only as a record key, excludes `Surname` and the constant `Year`, retains `Exited` as the outcome, creates the segment columns, and validates assignments before saving.

The generated customer-level file is saved locally at `data/processed/european_bank_segmented.csv`. The processed-data folder is git-ignored; regenerate it by running:

```powershell
.\.venv\Scripts\python.exe prepare_data.py
```

## Approved segment definitions and counts

Cutoffs were approved before applying them and were chosen without using `Exited`.

| Dimension | Definition | Customer count |
|---|---|---:|
| Age | Under 30 | 1,641 |
| Age | 30-45 | 6,248 |
| Age | 46-59 | 1,585 |
| Age | 60+ | 526 |
| Credit score | Low: 607 or below | 3,320 |
| Credit score | Medium: 608-696 | 3,415 |
| Credit score | High: 697 or above | 3,265 |
| Tenure | New: 0-3 years | 3,505 |
| Tenure | Mid-term: 4-6 years | 2,968 |
| Tenure | Long-term: 7-10 years | 3,527 |
| Balance | Zero balance | 3,617 |
| Balance | Low positive: above 0 through 119,839.69 | 3,192 |
| Balance | High positive: above 119,839.69 | 3,191 |

Age bands follow the project guide, with the age-60 boundary made non-overlapping: age 60 belongs to `60+`. Credit score boundaries use the observed 33rd and 67th percentile values (607 and 696). Tenure bands form three contiguous ranges over the observed 0-10 year values. Balance separates zero-balance customers, then splits positive balances at their observed median (119,839.69).

## Validation results

- All 10,000 input rows are represented in the generated dataset.
- `CustomerId` is present, unique, and retained only as a row key.
- `Surname` and `Year` are absent from the analysis dataset.
- `Exited` remains available as the outcome for the next churn-analysis step.
- Every customer has exactly one assigned group for each segmentation dimension.
- Counts for each dimension sum to 10,000; all defined groups are non-empty.
- Exact group counts were independently checked against the generated file.
- Boundary edge checks passed, including age 30/46/60, credit scores 607/608/696/697, tenure 3/4/6/7, and balances 0/0.01/119,839.69/119,839.70.

## Interpretation note

The 60+ age segment is smaller than the other age groups (526 customers), so later churn comparisons should show its count alongside its churn rate. The groups are large enough for descriptive comparisons, but segment results are associations and should not be interpreted as causes.
