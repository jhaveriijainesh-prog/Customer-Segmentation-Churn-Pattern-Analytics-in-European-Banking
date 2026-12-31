# Customer Churn Patterns in a Supplied European Banking Sample

## A descriptive segmentation analysis

**Study date:** 7 December 2026

**Study design:** Exploratory, descriptive analysis

**Dataset:** 10,000-record synthetic dataset (confirmed by project owner); source provenance not provided

> **Data-use warning:** The project owner confirmed that the supplied file is synthetic, not verified records from an identified bank. Its source, generation method, and license are undocumented. The results describe this file only, are not validated findings about a real bank, and must not be used to make customer-level decisions.

## Abstract

This paper describes how the recorded churn outcome varies across customer segments in a supplied synthetic European banking dataset, as confirmed by the project owner. The dataset contains 10,000 records, including 2,037 customers marked as exited (20.37%). Comparisons use counts and within-group churn rates across geography, age, gender, credit score, tenure, balance, product count, credit-card ownership, and activity status. Germany has the highest country-level rate (32.44%); ages 46–59 have the highest marginal age-group rate (51.10%); and the Germany-by-age 46–59 cell records 67.28% (331 of 492). Inactive customers have a 26.85% rate compared with 14.27% among active customers. Positive-balance groups are near 24%, while the zero-balance group is 13.82%. These are unadjusted descriptive associations: the data has no useful time variation, its source, generation method, sampling frame, and license are undocumented, and it contains no revenue or customer-lifetime-value measure. Extreme product-count rates occur in small groups, including 60 customers with four products, all marked as exited. Findings therefore motivate validation and further study, not causal explanations or targeting rules.

**Keywords:** customer attrition; banking; churn; exploratory data analysis; segmentation; descriptive statistics

## 1. Introduction

The supplied project brief asks for an overall churn measure, comparisons across customer segments and European regions, and exploration of engagement and financial profiles (Unified Mentor, n.d.). The present paper addresses those objectives using the supplied sample file, while narrowing conclusions to what its variables can support.

The research questions are:

1. How does the recorded churn rate vary across the available marginal customer segments?
2. How do geography and age, and activity and tenure, compare when examined jointly?
3. Do balance and estimated salary provide sufficient evidence to identify customer value or revenue exposure?

The third question is intentionally framed as a measurement check. The dataset contains account balance and estimated salary, but no revenue, cost-to-serve, margin, or lifetime-value variables. It can describe financial-profile associations; it cannot quantify the bank's financial loss from churn.

## 2. Context and related work

Customer attrition can be studied with methods that preserve event timing. For example, Van den Poel and Lariviere (2004) analyze attrition at a European financial-services company using proportional-hazards models and longitudinal behavioral data. That design supports a different question from the one addressed here: the supplied file has no meaningful variation in its `Year` field and no observed churn timeline. Consequently, this paper reports group proportions rather than time-to-event estimates or adjusted churn probabilities.

This distinction also limits interpretation. A higher observed rate in a group does not identify why customers exited, demonstrate that a characteristic caused churn, or estimate what would happen under an intervention. No causal or predictive model is fit in this study.

## 3. Data and methods

### 3.1 Dataset and validation

The supplied `European_Bank.csv` contains 10,000 rows and 14 columns (European_Bank.csv, n.d.). The project owner confirmed that the dataset is synthetic. The project audit found no missing values, malformed rows, duplicate customer identifiers, or invalid values in the binary outcome and engagement fields. The `Exited` field contains 2,037 ones and 7,963 zeroes. The file's source, generation method, sampling frame, collection process, and license were not provided.

`CustomerId` was kept only as a record key and excluded from comparisons. `Surname` was excluded because it is identifying text, and `Year` was excluded from segment comparisons because it is 2025 for every record. The raw CSV was not modified. No row-level records or identifiers are reproduced in this paper.

### 3.2 Segment definitions

The approved cutoffs were selected from the observed distributions without using `Exited`. Age was divided into Under 30, 30–45, 46–59, and 60+; an age of 60 belongs to the last group. Credit score groups are Low (≤607), Medium (608–696), and High (≥697). Tenure groups are New (0–3 years), Mid-term (4–6), and Long-term (7–10). Balance groups are Zero balance, Low positive balance (>0 through 119,839.69), and High positive balance (>119,839.69). Geography, gender, product count, credit-card ownership, and activity status were also compared.

### 3.3 Measures

For each group, the churn rate is:

**Churn rate = exited count in the group / customer count in the group × 100.**

The share of churners is the group's exited count divided by all 2,037 exited records. Counts accompany rates so denominators and group sizes remain visible. Rates are rounded to two decimal places. Every marginal table reconciles to 10,000 customers and 2,037 exited records; joint tables reconcile to the same totals when all cells are included.

The analysis is descriptive and unadjusted. No hypothesis tests, confidence intervals, causal estimands, customer-level targeting rules, or predictive models are reported. This avoids implying inferential precision that the data provenance and sampling design do not establish.

## 4. Results

### 4.1 Overall and marginal segment comparisons

The overall observed churn rate is 20.37% (2,037 / 10,000). Table 1 shows the counts, rates, and contribution to all exited records for every evaluated marginal segment.

**Table 1. Marginal churn comparisons**

| Dimension | Segment | Customers | Exited | Churn rate | Share of exited |
|---|---|---:|---:|---:|---:|
| Geography | France | 5,014 | 810 | 16.15% | 39.76% |
| Geography | Germany | 2,509 | 814 | 32.44% | 39.96% |
| Geography | Spain | 2,477 | 413 | 16.67% | 20.27% |
| Age | Under 30 | 1,641 | 124 | 7.56% | 6.09% |
| Age | 30–45 | 6,248 | 956 | 15.30% | 46.93% |
| Age | 46–59 | 1,585 | 810 | 51.10% | 39.76% |
| Age | 60+ | 526 | 147 | 27.95% | 7.22% |
| Gender | Female | 4,543 | 1,139 | 25.07% | 55.92% |
| Gender | Male | 5,457 | 898 | 16.46% | 44.08% |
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
| Activity | Inactive | 4,849 | 1,302 | 26.85% | 63.92% |
| Activity | Active | 5,151 | 735 | 14.27% | 36.08% |

*Note.* Rates are within-segment exited counts divided by customers in that segment. Share of exited uses all 2,037 exited records as the denominator.

Germany's rate is 15.77–16.29 percentage points above the rates in Spain and France, respectively. The 46–59 age group has the highest marginal age rate (51.10%, n=1,585), while the smaller 60+ group has a 27.95% rate (n=526). Female customers have a higher observed rate than male customers in this file (25.07% versus 16.46%). Credit-score and credit-card groups have relatively close rates; marginal tenure rates range from 19.51% to 21.14%.

Product-count rates are non-monotonic and especially pronounced in the smallest groups: 82.71% for three-product customers (n=266) and 100.00% for four-product customers (n=60). All 60 four-product records are marked exited. This warrants a data-definition and provenance check before any substantive interpretation.

![Figure 1. Observed churn rate by geography](reports/figures/01_churn_by_geography.png)

### 4.2 Geography and age

Table 2 examines age groups within each geography. The 46–59 group has the highest rate in all three countries; Germany has the highest observed rate within every age band.

**Table 2. Geography-by-age comparison**

| Geography | Age group | Customers | Exited | Churn rate |
|---|---|---:|---:|---:|
| France | Under 30 | 866 | 45 | 5.20% |
| France | 30–45 | 3,168 | 376 | 11.87% |
| France | 46–59 | 706 | 321 | 45.47% |
| France | 60+ | 274 | 68 | 24.82% |
| Germany | Under 30 | 372 | 47 | 12.63% |
| Germany | 30–45 | 1,522 | 385 | 25.30% |
| Germany | 46–59 | 492 | 331 | 67.28% |
| Germany | 60+ | 123 | 51 | 41.46% |
| Spain | Under 30 | 403 | 32 | 7.94% |
| Spain | 30–45 | 1,558 | 195 | 12.52% |
| Spain | 46–59 | 387 | 158 | 40.83% |
| Spain | 60+ | 129 | 28 | 21.71% |

*Note.* Cell rates are unadjusted. The Germany-by-age 46–59 rate is 331 / 492 = 67.28%; the denominator should be considered alongside the rate.

![Figure 2. Churn rates across age and geography](reports/figures/02_churn_by_age_and_geography.png)

### 4.3 Activity and tenure

Inactive customers have higher observed rates than active customers in each tenure group. The differences are 12.82 percentage points for new customers, 12.71 for mid-term customers, and 12.37 for long-term customers. Within both activity groups, rates decline modestly across the tenure bands.

**Table 3. Activity-by-tenure comparison**

| Activity | Tenure group | Customers | Exited | Churn rate |
|---|---|---:|---:|---:|
| Inactive | New (0–3) | 1,633 | 457 | 27.99% |
| Inactive | Mid-term (4–6) | 1,463 | 394 | 26.93% |
| Inactive | Long-term (7–10) | 1,753 | 451 | 25.73% |
| Active | New (0–3) | 1,872 | 284 | 15.17% |
| Active | Mid-term (4–6) | 1,505 | 214 | 14.22% |
| Active | Long-term (7–10) | 1,774 | 237 | 13.36% |

![Figure 3. Churn rates by activity and tenure](reports/figures/03_churn_by_activity_and_tenure.png)

### 4.4 Balance and estimated salary

The low- and high-positive-balance groups have similar rates (24.00% and 24.16%), compared with 13.82% among customers with zero balance. The high-positive-balance group contains 3,191 customers and 771 exited records. These measures do not identify which customers are more profitable to the bank.

**Table 4. Balance-group churn and medians**

| Balance group | Customers | Exited | Churn rate | Median balance | Median estimated salary |
|---|---:|---:|---:|---:|---:|
| Zero balance | 3,617 | 500 | 13.82% | 0.00 | 98,618.79 |
| Low positive balance | 3,192 | 766 | 24.00% | 100,181.98 | 101,910.58 |
| High positive balance | 3,191 | 771 | 24.16% | 139,528.23 | 100,601.73 |

**Table 5. Median salary by balance group and recorded status**

| Balance group | Status | Customers | Median balance | Median estimated salary |
|---|---|---:|---:|---:|
| Zero balance | Retained | 3,117 | 0.00 | 98,015.85 |
| Zero balance | Exited | 500 | 0.00 | 100,881.12 |
| Low positive balance | Retained | 2,426 | 99,157.51 | 100,600.72 |
| Low positive balance | Exited | 766 | 103,640.01 | 107,744.80 |
| High positive balance | Retained | 2,420 | 139,780.88 | 100,754.45 |
| High positive balance | Exited | 771 | 137,946.39 | 99,347.80 |

Salary differences between exited and retained customers change direction across balance groups. No consistent salary pattern is evident in these medians.

![Figure 4. Churn rate by balance group](reports/figures/04_churn_by_balance_group.png)

## 5. Discussion

Three patterns merit validation. First, the Germany and 46–59 marginal rates are elevated in this sample, and the Germany-by-age 46–59 cell is 67.28%. Second, inactivity is associated with higher churn rates across all three tenure bands. Third, the product-count pattern is extreme and non-monotonic, with all four-product records marked exited.

These observations are screening signals, not explanations. Geography, age, activity, products, balances, and other characteristics overlap; the marginal tables do not isolate their independent relationships. For example, the Germany-by-age rate could reflect unobserved product mix, service experience, sample construction, or another factor. The data cannot distinguish among these possibilities.

The balance results also answer the high-value question negatively. A high balance is not equivalent to profitability, and estimated salary is not bank revenue or customer lifetime value. Without contribution margin, relationship revenue, servicing cost, and a defensible value definition, the number of exited high-balance customers cannot be converted into revenue risk.

The contrast with longitudinal attrition research is material. Van den Poel and Lariviere (2004) use time-to-event methods and behavioral information over time. In the present dataset, the constant `Year` field and lack of an exit timeline prevent analysis of when churn occurs, whether inactivity precedes exit, or how customer behavior changes before exit.

## 6. Recommendations

1. **Validate the source and definitions.** Establish the dataset's origin, sampling method, churn-label meaning, time window, and product-count rules. Specifically investigate why all 60 four-product records and 220 of 266 three-product records are marked exited.
2. **Investigate regional and age patterns before proposing causes.** If legitimate operational data becomes available, review Germany and the 46–59 group with service, product-journey, complaint, and customer-feedback evidence. Treat the results as aggregate questions, not customer-treatment rules.
3. **Test inactivity as a possible early-warning indicator.** With appropriate real data, check whether inactivity precedes recorded exits, define an opt-in supportive intervention, and evaluate incremental retention against a credible comparison group. Do not assume that activity itself prevents churn.
4. **Use a validated value measure for financial prioritization.** Obtain relationship-level revenue, costs, and customer-value measures before assessing financial exposure. Do not substitute account balance or estimated salary.
5. **Apply fairness and privacy safeguards.** Keep demographic and geographic findings descriptive, assess outcome differences, and do not use age, gender, or location alone to restrict or differentiate customer service. Use only the minimum necessary data and aggregate reporting for exploratory work.
6. **Repeat the analysis on representative longitudinal data.** A defined sampling frame and timestamped behavior and exit events would allow cohort tracking and, if justified, adjusted time-to-event analysis.

## 7. Limitations

- **Unknown provenance and representativeness:** The supplied file is described as sample data, but its source, population, construction, and license are not documented. The results cannot be generalized to an identified bank or the European banking sector.
- **No time sequence:** `Year` is 2025 for every row, and no churn date or customer history is available. The analysis cannot establish temporal order, churn trends, or hazard rates.
- **Unadjusted comparisons:** Group rates are marginal or two-way summaries. They do not control for confounding, interaction beyond the displayed tables, or selection effects.
- **Small extreme groups:** The three-product (n=266) and four-product (n=60) groups have extreme rates; the 60+ segment and some geography-age cells are also relatively small. Their rates should be read with denominators and validated before interpretation.
- **No business-value variables:** Balance and estimated salary cannot measure revenue, profitability, cost-to-serve, or lifetime value.
- **No inferential or predictive validation:** The purpose is descriptive. No significance tests, out-of-sample validation, or causal evaluation was performed.
- **Potential fairness concerns:** Age, gender, and geography are descriptive dimensions only. This analysis does not establish a legitimate basis for differential customer treatment.

## 8. Reproducibility and data availability

The analysis was produced with the repository's Python environment using pandas. The raw file is retained unchanged; `prepare_data.py` validates it and creates the local, Git-ignored prepared dataset. The tables were independently recomputed from that prepared file. Reproduce the data preparation and static figures from PowerShell at the repository root:

```powershell
.\.venv\Scripts\python.exe prepare_data.py
.\.venv\Scripts\python.exe create_churn_charts.py
```

The processed customer-level CSV is not included in Git or in this paper. The paper includes aggregate counts only. Dataset provenance and license were not supplied, so any redistribution or operational use requires separate authorization and validation.

## 9. Conclusion

The supplied sample records an overall churn rate of 20.37%, with notable unadjusted differences by geography, age, activity, product count, and balance group. The joint comparisons sharpen where rates are concentrated in this file, particularly the Germany-by-age 46–59 cell and inactivity within each tenure band. They do not reveal causes, future churn probabilities, or financial value. The most defensible next actions are to validate provenance and anomalous subgroup definitions, investigate patterns using appropriate operational evidence, and repeat the analysis on representative longitudinal data before considering interventions.

## References

European_Bank.csv. (n.d.). *Supplied sample dataset* [Source, sampling frame, and license not stated].

Unified Mentor. (n.d.). *Customer Segmentation & Churn Pattern Analytics in European Banking: Technical documentation* [Project guide].

Van den Poel, D., & Lariviere, B. (2004). Customer attrition analysis for financial services using proportional hazard models. *European Journal of Operational Research, 157*(1), 196–217. https://doi.org/10.1016/S0377-2217(03)00069-9
