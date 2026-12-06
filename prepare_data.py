"""Prepare and validate the analysis dataset with documented customer segments."""

from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parent
SOURCE_PATH = ROOT / "European_Bank.csv"
OUTPUT_PATH = ROOT / "data" / "processed" / "european_bank_segmented.csv"
BALANCE_MEDIAN = 119_839.69


def main() -> None:
    raw = pd.read_csv(SOURCE_PATH)
    expected_rows = 10_000
    required_columns = {
        "Year",
        "CustomerId",
        "Surname",
        "CreditScore",
        "Geography",
        "Gender",
        "Age",
        "Tenure",
        "Balance",
        "NumOfProducts",
        "HasCrCard",
        "IsActiveMember",
        "EstimatedSalary",
        "Exited",
    }

    missing_columns = required_columns - set(raw.columns)
    if missing_columns:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing_columns)}")
    if len(raw) != expected_rows:
        raise ValueError(f"Expected {expected_rows} rows, found {len(raw)}")
    if raw["CustomerId"].isna().any() or not raw["CustomerId"].is_unique:
        raise ValueError("CustomerId must be present and unique for use as a record key")
    if raw.isna().any().any():
        raise ValueError("Dataset contains missing values; resolve these before segmentation")
    if (raw["Balance"] < 0).any():
        raise ValueError("Balance values must be non-negative")
    if not raw["Tenure"].between(0, 10).all():
        raise ValueError("Tenure values must be between 0 and 10 for the approved bands")

    # Keep CustomerId only as a record key; names and constant Year are not features.
    data = raw.drop(columns=["Surname", "Year"]).copy()
    data["AgeGroup"] = pd.cut(
        data["Age"],
        bins=[-float("inf"), 30, 46, 60, float("inf")],
        labels=["Under 30", "30-45", "46-59", "60+"],
        right=False,
    )
    data["CreditScoreGroup"] = pd.cut(
        data["CreditScore"],
        bins=[-float("inf"), 607, 696, float("inf")],
        labels=["Low", "Medium", "High"],
        right=True,
    )
    data["TenureGroup"] = pd.cut(
        data["Tenure"],
        bins=[-float("inf"), 4, 7, float("inf")],
        labels=["New (0-3)", "Mid-term (4-6)", "Long-term (7-10)"],
        right=False,
    )
    data["BalanceGroup"] = pd.cut(
        data["Balance"],
        bins=[-float("inf"), 0, BALANCE_MEDIAN, float("inf")],
        labels=["Zero balance", "Low positive balance", "High positive balance"],
        right=True,
    )

    group_columns = ["AgeGroup", "CreditScoreGroup", "TenureGroup", "BalanceGroup"]
    if data[group_columns].isna().any().any():
        missing_groups = {
            column: int(data[column].isna().sum())
            for column in group_columns
            if data[column].isna().any()
        }
        raise ValueError(f"Some records were not assigned to a segment: {missing_groups}")

    for column in group_columns:
        counts = data[column].value_counts(sort=False)
        if int(counts.sum()) != expected_rows or (counts == 0).any():
            raise ValueError(f"Invalid segment counts for {column}: {counts.to_dict()}")

    if {"Surname", "Year"} & set(data.columns):
        raise ValueError("Name or constant Year unexpectedly remains in the analysis dataset")
    if "CustomerId" not in data.columns or "Exited" not in data.columns:
        raise ValueError("Output must retain CustomerId as a key and Exited as the outcome")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    data.to_csv(OUTPUT_PATH, index=False)

    print(f"Prepared {len(data):,} rows at {OUTPUT_PATH.relative_to(ROOT)}")
    print("CustomerId retained as a record key; Surname and Year excluded.")
    for column in group_columns:
        print(f"\n{column}:")
        print(data[column].value_counts(sort=False).to_string())


if __name__ == "__main__":
    main()
