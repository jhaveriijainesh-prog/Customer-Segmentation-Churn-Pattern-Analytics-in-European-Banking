"""Generate validated Step 3 churn charts from the prepared customer data."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import PercentFormatter


ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "data" / "processed" / "european_bank_segmented.csv"
OUTPUT_DIR = ROOT / "reports" / "figures"
EXPECTED_CUSTOMERS = 10_000
EXPECTED_CHURNERS = 2_037
GEOGRAPHY_ORDER = ["France", "Germany", "Spain"]
AGE_ORDER = ["Under 30", "30-45", "46-59", "60+"]
TENURE_ORDER = ["New (0-3)", "Mid-term (4-6)", "Long-term (7-10)"]
BALANCE_ORDER = ["Zero balance", "Low positive balance", "High positive balance"]
NAVY = "#315A7D"
BLUE = "#4C88A8"
CORAL = "#D45D5D"
GOLD = "#D9A441"
GRAY = "#6B7280"


def load_data() -> pd.DataFrame:
    data = pd.read_csv(DATA_PATH)
    required_columns = {
        "Exited",
        "Geography",
        "AgeGroup",
        "TenureGroup",
        "BalanceGroup",
        "Balance",
        "EstimatedSalary",
        "IsActiveMember",
    }
    missing_columns = required_columns - set(data.columns)
    if missing_columns:
        raise ValueError(f"Prepared data is missing columns: {sorted(missing_columns)}")
    if len(data) != EXPECTED_CUSTOMERS:
        raise ValueError(f"Expected {EXPECTED_CUSTOMERS} customers, found {len(data)}")
    if data[list(required_columns)].isna().any().any():
        raise ValueError("Prepared data contains missing values in chart fields")
    if not data["Exited"].isin([0, 1]).all():
        raise ValueError("Exited must contain only 0 and 1")
    if int(data["Exited"].sum()) != EXPECTED_CHURNERS:
        raise ValueError(
            f"Expected {EXPECTED_CHURNERS} churners, found {int(data['Exited'].sum())}"
        )
    return data


def summarize(data: pd.DataFrame, group_columns: list[str]) -> pd.DataFrame:
    summary = (
        data.groupby(group_columns, observed=True)
        .agg(customers=("Exited", "size"), churners=("Exited", "sum"))
        .reset_index()
    )
    summary["churn_rate_pct"] = (
        summary["churners"] / summary["customers"] * 100
    )
    if int(summary["customers"].sum()) != EXPECTED_CUSTOMERS:
        raise ValueError(f"Customer totals do not reconcile for {group_columns}")
    if int(summary["churners"].sum()) != EXPECTED_CHURNERS:
        raise ValueError(f"Churner totals do not reconcile for {group_columns}")
    return summary


def add_baseline(ax: plt.Axes, baseline_pct: float) -> None:
    ax.axhline(
        baseline_pct,
        color=GRAY,
        linestyle="--",
        linewidth=1.2,
        label=f"Overall rate: {baseline_pct:.2f}%",
        zorder=1,
    )
    ax.yaxis.set_major_formatter(PercentFormatter(xmax=100))
    ax.set_ylabel("Churn rate")
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#E5E7EB", linewidth=0.8)
    ax.spines[["top", "right"]].set_visible(False)


def add_source_note(fig: plt.Figure, note: str) -> None:
    fig.text(
        0.01,
        0.01,
        f"Source: prepared sample dataset. {note} Descriptive association, not causation.",
        color=GRAY,
        fontsize=8,
    )


def save_geography_chart(data: pd.DataFrame, baseline_pct: float) -> Path:
    summary = summarize(data, ["Geography"]).set_index("Geography").reindex(
        GEOGRAPHY_ORDER
    )
    if summary.isna().any().any():
        raise ValueError("Geography chart is missing one or more expected groups")

    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(
        summary.index,
        summary["churn_rate_pct"],
        color=[BLUE, CORAL, BLUE],
        width=0.62,
        zorder=2,
    )
    labels = [
        f"{rate:.2f}%\n{int(churners):,} / {int(customers):,}"
        for rate, churners, customers in zip(
            summary["churn_rate_pct"], summary["churners"], summary["customers"]
        )
    ]
    ax.bar_label(bars, labels=labels, padding=4, fontsize=9)
    ax.set_title("Churn rate by geography", loc="left", fontsize=15, weight="bold")
    ax.set_xlabel("Geography")
    ax.set_ylim(0, max(summary["churn_rate_pct"]) * 1.28)
    add_baseline(ax, baseline_pct)
    ax.legend(frameon=False, loc="upper right")
    add_source_note(fig, "Labels show churners / customers.")
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    output_path = OUTPUT_DIR / "01_churn_by_geography.png"
    fig.savefig(output_path, dpi=180, bbox_inches="tight")
    plt.close(fig)
    return output_path


def save_age_geography_chart(data: pd.DataFrame) -> Path:
    summary = summarize(data, ["AgeGroup", "Geography"])
    rates = summary.pivot(index="AgeGroup", columns="Geography", values="churn_rate_pct")
    counts = summary.pivot(index="AgeGroup", columns="Geography", values="customers")
    churners = summary.pivot(index="AgeGroup", columns="Geography", values="churners")
    rates = rates.reindex(index=AGE_ORDER, columns=GEOGRAPHY_ORDER)
    counts = counts.reindex(index=AGE_ORDER, columns=GEOGRAPHY_ORDER)
    churners = churners.reindex(index=AGE_ORDER, columns=GEOGRAPHY_ORDER)
    if rates.isna().any().any() or counts.isna().any().any():
        raise ValueError("Geography-by-age chart is missing one or more expected groups")

    fig, ax = plt.subplots(figsize=(9, 6))
    image = ax.imshow(rates, cmap="YlOrRd", vmin=0, vmax=70, aspect="auto")
    ax.set_xticks(range(len(GEOGRAPHY_ORDER)), labels=GEOGRAPHY_ORDER)
    ax.set_yticks(range(len(AGE_ORDER)), labels=AGE_ORDER)
    ax.set_xlabel("Geography")
    ax.set_ylabel("Age group")
    ax.set_title(
        "Churn rate by age and geography",
        loc="left",
        fontsize=15,
        weight="bold",
    )
    for row in range(len(AGE_ORDER)):
        for column in range(len(GEOGRAPHY_ORDER)):
            rate = rates.iloc[row, column]
            churner_count = int(churners.iloc[row, column])
            customer_count = int(counts.iloc[row, column])
            color = "white" if rate >= 42 else "#1F2937"
            ax.text(
                column,
                row,
                f"{rate:.2f}%\n{churner_count:,} / {customer_count:,}",
                ha="center",
                va="center",
                color=color,
                fontsize=9,
                weight="bold",
            )
    colorbar = fig.colorbar(image, ax=ax, pad=0.03)
    colorbar.set_label("Churn rate (%)")
    add_source_note(fig, "Cell labels show churners / customers.")
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    output_path = OUTPUT_DIR / "02_churn_by_age_and_geography.png"
    fig.savefig(output_path, dpi=180, bbox_inches="tight")
    plt.close(fig)
    return output_path


def save_activity_tenure_chart(data: pd.DataFrame, baseline_pct: float) -> Path:
    summary = summarize(data, ["IsActiveMember", "TenureGroup"])
    statuses = [0, 1]
    status_labels = {0: "Inactive", 1: "Active"}
    colors = {0: GOLD, 1: NAVY}
    x_positions = list(range(len(TENURE_ORDER)))
    width = 0.34
    offset = width / 2
    fig, ax = plt.subplots(figsize=(10, 6))

    for status, shift in zip(statuses, [-offset, offset]):
        subset = (
            summary[summary["IsActiveMember"] == status]
            .set_index("TenureGroup")
            .reindex(TENURE_ORDER)
        )
        if subset.isna().any().any():
            raise ValueError("Activity-by-tenure chart is missing an expected group")
        bars = ax.bar(
            [position + shift for position in x_positions],
            subset["churn_rate_pct"],
            width=width,
            color=colors[status],
            label=status_labels[status],
            zorder=2,
        )
        labels = [
            f"{rate:.2f}%\n{int(churners):,} / {int(customers):,}"
            for rate, churners, customers in zip(
                subset["churn_rate_pct"], subset["churners"], subset["customers"]
            )
        ]
        ax.bar_label(bars, labels=labels, padding=3, fontsize=8)

    ax.set_xticks(x_positions, labels=TENURE_ORDER)
    ax.set_title(
        "Churn by activity status and tenure",
        loc="left",
        fontsize=15,
        weight="bold",
    )
    ax.set_xlabel("Tenure group")
    ax.set_ylim(0, max(summary["churn_rate_pct"]) * 1.38)
    add_baseline(ax, baseline_pct)
    ax.legend(frameon=False, loc="upper right")
    add_source_note(fig, "Labels show churners / customers.")
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    output_path = OUTPUT_DIR / "03_churn_by_activity_and_tenure.png"
    fig.savefig(output_path, dpi=180, bbox_inches="tight")
    plt.close(fig)
    return output_path


def save_balance_chart(data: pd.DataFrame, baseline_pct: float) -> Path:
    summary = summarize(data, ["BalanceGroup"]).set_index("BalanceGroup").reindex(
        BALANCE_ORDER
    )
    if summary.isna().any().any():
        raise ValueError("Balance chart is missing one or more expected groups")

    fig, ax = plt.subplots(figsize=(9, 5.5))
    bars = ax.bar(
        summary.index,
        summary["churn_rate_pct"],
        color=[GRAY, BLUE, CORAL],
        width=0.62,
        zorder=2,
    )
    labels = [
        f"{rate:.2f}%\n{int(churners):,} / {int(customers):,}"
        for rate, churners, customers in zip(
            summary["churn_rate_pct"], summary["churners"], summary["customers"]
        )
    ]
    ax.bar_label(bars, labels=labels, padding=4, fontsize=9)
    ax.set_title("Churn rate by balance group", loc="left", fontsize=15, weight="bold")
    ax.set_xlabel("Balance group")
    ax.set_ylim(0, max(summary["churn_rate_pct"]) * 1.35)
    ax.tick_params(axis="x", labelrotation=8)
    add_baseline(ax, baseline_pct)
    ax.legend(frameon=False, loc="upper right")
    add_source_note(fig, "Labels show churners / customers.")
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    output_path = OUTPUT_DIR / "04_churn_by_balance_group.png"
    fig.savefig(output_path, dpi=180, bbox_inches="tight")
    plt.close(fig)
    return output_path


def main() -> None:
    data = load_data()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    baseline_pct = float(data["Exited"].mean() * 100)
    chart_paths = [
        save_geography_chart(data, baseline_pct),
        save_age_geography_chart(data),
        save_activity_tenure_chart(data, baseline_pct),
        save_balance_chart(data, baseline_pct),
    ]
    print(f"Generated {len(chart_paths)} charts in {OUTPUT_DIR.relative_to(ROOT)}:")
    for chart_path in chart_paths:
        print(f"- {chart_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
