"""Interactive Streamlit dashboard for the sample churn analysis."""

from pathlib import Path

import pandas as pd
import streamlit as st

from prepare_data import main as prepare_data


ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "data" / "processed" / "european_bank_segmented.csv"
EXPECTED_CUSTOMERS = 10_000
EXPECTED_CHURNERS = 2_037
GEOGRAPHY_ORDER = ["France", "Germany", "Spain"]
AGE_ORDER = ["Under 30", "30-45", "46-59", "60+"]
TENURE_ORDER = ["New (0-3)", "Mid-term (4-6)", "Long-term (7-10)"]
BALANCE_ORDER = ["Zero balance", "Low positive balance", "High positive balance"]
SCORE_ORDER = ["Low", "Medium", "High"]
DIMENSIONS = {
    "Geography": "Geography",
    "Age group": "AgeGroup",
    "Gender": "Gender",
    "Credit score group": "CreditScoreGroup",
    "Tenure group": "TenureGroup",
    "Balance group": "BalanceGroup",
    "Number of products": "NumOfProducts",
    "Credit-card ownership": "CreditCardStatus",
    "Activity status": "ActivityStatus",
}
GROUP_ORDERS = {
    "Geography": GEOGRAPHY_ORDER,
    "AgeGroup": AGE_ORDER,
    "CreditScoreGroup": SCORE_ORDER,
    "TenureGroup": TENURE_ORDER,
    "BalanceGroup": BALANCE_ORDER,
    "ActivityStatus": ["Inactive", "Active"],
    "CreditCardStatus": ["No", "Yes"],
}


@st.cache_data(show_spinner=False)
def load_data() -> pd.DataFrame:
    if not DATA_PATH.is_file():
        prepare_data()

    data = pd.read_csv(DATA_PATH)
    required_columns = {
        "Exited",
        "Geography",
        "Gender",
        "AgeGroup",
        "CreditScoreGroup",
        "TenureGroup",
        "BalanceGroup",
        "NumOfProducts",
        "HasCrCard",
        "IsActiveMember",
        "Balance",
        "EstimatedSalary",
    }
    missing_columns = required_columns - set(data.columns)
    if missing_columns:
        raise ValueError(f"Prepared data is missing columns: {sorted(missing_columns)}")
    if len(data) != EXPECTED_CUSTOMERS:
        raise ValueError(f"Expected {EXPECTED_CUSTOMERS} customers, found {len(data)}")
    if data[list(required_columns)].isna().any().any():
        raise ValueError("Prepared data contains missing values in dashboard fields")
    for column in ["Exited", "HasCrCard", "IsActiveMember"]:
        if not data[column].isin([0, 1]).all():
            raise ValueError(f"{column} must contain only 0 and 1")
    if int(data["Exited"].sum()) != EXPECTED_CHURNERS:
        raise ValueError(
            f"Expected {EXPECTED_CHURNERS} churners, found {int(data['Exited'].sum())}"
        )

    data["ActivityStatus"] = data["IsActiveMember"].map({0: "Inactive", 1: "Active"})
    data["CreditCardStatus"] = data["HasCrCard"].map({0: "No", 1: "Yes"})
    return data


def summarize_churn(data: pd.DataFrame, column: str) -> pd.DataFrame:
    summary = (
        data.groupby(column, observed=True)
        .agg(Customers=("Exited", "size"), Churners=("Exited", "sum"))
        .reset_index()
        .rename(columns={column: "Segment"})
    )
    summary["Segment"] = summary["Segment"].astype(str)
    summary["Retained"] = summary["Customers"] - summary["Churners"]
    summary["Churn rate (%)"] = summary["Churners"] / summary["Customers"] * 100

    total_churners = int(summary["Churners"].sum())
    if total_churners:
        summary["Share of filtered churners (%)"] = (
            summary["Churners"] / total_churners * 100
        )
    else:
        summary["Share of filtered churners (%)"] = float("nan")

    order = GROUP_ORDERS.get(column)
    if order:
        summary["_order"] = summary["Segment"].map(
            {label: index for index, label in enumerate(order)}
        )
        summary = summary.sort_values("_order").drop(columns="_order")
    else:
        summary = summary.sort_values("Segment")
    return summary.reset_index(drop=True)


def summarize_cross(data: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    summary = (
        data.groupby(columns, observed=True)
        .agg(Customers=("Exited", "size"), Churners=("Exited", "sum"))
        .reset_index()
    )
    summary["Churn rate (%)"] = summary["Churners"] / summary["Customers"] * 100
    sort_columns = []
    temporary_columns = []
    for column in columns:
        order = GROUP_ORDERS.get(column)
        if order:
            order_column = f"_{column}_order"
            summary[order_column] = summary[column].map(
                {label: index for index, label in enumerate(order)}
            )
            sort_columns.append(order_column)
            temporary_columns.append(order_column)
        else:
            sort_columns.append(column)
    return (
        summary.sort_values(sort_columns)
        .drop(columns=temporary_columns)
        .reset_index(drop=True)
    )


def format_summary(summary: pd.DataFrame) -> pd.DataFrame:
    formatted = summary.copy()
    formatted["Churn rate (%)"] = formatted["Churn rate (%)"].map(
        lambda value: f"{value:.2f}%"
    )
    formatted["Share of filtered churners (%)"] = formatted[
        "Share of filtered churners (%)"
    ].map(lambda value: f"{value:.2f}%" if pd.notna(value) else "—")
    return formatted


def apply_filters(data: pd.DataFrame) -> pd.DataFrame:
    with st.sidebar:
        st.header("Filter the sample")
        st.caption("Filters update all dashboard tabs.")
        st.caption(
            "Filters apply together: a customer must match every selected value."
        )
        geography = st.multiselect(
            "Geography",
            GEOGRAPHY_ORDER,
            default=GEOGRAPHY_ORDER,
        )
        age_groups = st.multiselect(
            "Age group",
            AGE_ORDER,
            default=AGE_ORDER,
        )
        genders = sorted(data["Gender"].unique().tolist())
        gender = st.multiselect("Gender", genders, default=genders)
        score_groups = st.multiselect(
            "Credit score group",
            SCORE_ORDER,
            default=SCORE_ORDER,
        )
        tenure_groups = st.multiselect(
            "Tenure group",
            TENURE_ORDER,
            default=TENURE_ORDER,
        )
        balance_groups = st.multiselect(
            "Balance group",
            BALANCE_ORDER,
            default=BALANCE_ORDER,
        )
        product_counts = sorted(data["NumOfProducts"].unique().tolist())
        products = st.multiselect(
            "Number of products",
            product_counts,
            default=product_counts,
        )
        activity = st.selectbox(
            "Activity status",
            ["All", "Inactive", "Active"],
            index=0,
        )
        credit_card = st.selectbox(
            "Credit-card ownership",
            ["All", "No", "Yes"],
            index=0,
        )

    filtered = data[
        data["Geography"].isin(geography)
        & data["AgeGroup"].isin(age_groups)
        & data["Gender"].isin(gender)
        & data["CreditScoreGroup"].isin(score_groups)
        & data["TenureGroup"].isin(tenure_groups)
        & data["BalanceGroup"].isin(balance_groups)
        & data["NumOfProducts"].isin(products)
    ]
    if activity != "All":
        filtered = filtered[filtered["ActivityStatus"] == activity]
    if credit_card != "All":
        filtered = filtered[filtered["CreditCardStatus"] == credit_card]
    return filtered


def render_kpis(data: pd.DataFrame) -> None:
    customers = len(data)
    churners = int(data["Exited"].sum())
    retained = customers - churners
    churn_rate = churners / customers * 100
    retention_rate = retained / customers * 100

    customer_column, churner_column, rate_column, retained_column = st.columns(4)
    customer_column.metric("Customers", f"{customers:,}")
    churner_column.metric(
        "Churners",
        f"{churners:,}",
        help=f"{churners:,} exited out of {customers:,} filtered customers.",
    )
    rate_column.metric("Churn rate", f"{churn_rate:.2f}%")
    retained_column.metric(
        "Retained",
        f"{retained:,}",
        help=f"Retention rate in this filtered group: {retention_rate:.2f}%.",
    )


def render_overview(data: pd.DataFrame) -> None:
    overview_columns = ["Segment", "Customers", "Churners", "Churn rate (%)"]
    st.subheader("Geography comparison")
    geography_summary = summarize_churn(data, "Geography")
    geography_chart, geography_table = st.columns([1.5, 1])
    with geography_chart:
        st.bar_chart(
            geography_summary,
            x="Segment",
            y="Churn rate (%)",
            color="#4C88A8",
            width="stretch",
        )
        filtered_rate = data["Exited"].mean() * 100
        st.caption(f"Overall filtered-cohort churn baseline: {filtered_rate:.2f}%.")
    with geography_table:
        st.dataframe(
            format_summary(geography_summary)[overview_columns],
            hide_index=True,
            width="stretch",
        )

    age_column, tenure_column = st.columns(2)
    with age_column:
        st.subheader("Churn by age")
        age_summary = summarize_churn(data, "AgeGroup")
        st.bar_chart(
            age_summary,
            x="Segment",
            y="Churn rate (%)",
            color="#D45D5D",
            width="stretch",
        )
        st.dataframe(
            format_summary(age_summary)[overview_columns],
            hide_index=True,
            width="stretch",
        )
    with tenure_column:
        st.subheader("Churn by tenure")
        tenure_summary = summarize_churn(data, "TenureGroup")
        st.bar_chart(
            tenure_summary,
            x="Segment",
            y="Churn rate (%)",
            color="#D9A441",
            width="stretch",
        )
        st.dataframe(
            format_summary(tenure_summary)[overview_columns],
            hide_index=True,
            width="stretch",
        )


def render_segments(data: pd.DataFrame) -> None:
    selected_dimension = st.selectbox("Compare customers by", list(DIMENSIONS))
    group_column = DIMENSIONS[selected_dimension]
    summary = summarize_churn(data, group_column)

    st.bar_chart(
        summary,
        x="Segment",
        y="Churn rate (%)",
        color="#4C88A8",
        width="stretch",
    )
    st.dataframe(
        format_summary(summary),
        hide_index=True,
        width="stretch",
    )

    st.subheader("Drill-down comparisons")
    age_geography = summarize_cross(data, ["AgeGroup", "Geography"]).rename(
        columns={"AgeGroup": "Age group"}
    )
    age_geography["Churn rate (%)"] = age_geography["Churn rate (%)"].map(
        lambda value: f"{value:.2f}%"
    )
    activity_tenure = summarize_cross(data, ["ActivityStatus", "TenureGroup"]).rename(
        columns={
            "ActivityStatus": "Activity status",
            "TenureGroup": "Tenure group",
        }
    )
    activity_tenure["Churn rate (%)"] = activity_tenure["Churn rate (%)"].map(
        lambda value: f"{value:.2f}%"
    )
    age_column, activity_column = st.columns(2)
    with age_column:
        st.markdown("**Age × geography**")
        st.dataframe(age_geography, hide_index=True, width="stretch", height=460)
    with activity_column:
        st.markdown("**Activity × tenure**")
        st.dataframe(activity_tenure, hide_index=True, width="stretch")


def render_financial_profile(data: pd.DataFrame) -> None:
    st.caption(
        "Balance and estimated salary are exploratory financial indicators, not "
        "profitability, revenue, or customer lifetime value."
    )
    balance_options = ["All matching balance groups", *BALANCE_ORDER]
    selected_balance = st.selectbox("Balance proxy group", balance_options)
    if selected_balance == "All matching balance groups":
        financial_data = data
    else:
        financial_data = data[data["BalanceGroup"] == selected_balance]

    if financial_data.empty:
        st.info("No customers match this balance group and the current sidebar filters.")
        return

    customers = len(financial_data)
    churners = int(financial_data["Exited"].sum())
    churn_rate = churners / customers * 100
    median_balance = financial_data["Balance"].median()
    median_salary = financial_data["EstimatedSalary"].median()
    metric_columns = st.columns(5)
    metric_columns[0].metric("Customers in view", f"{customers:,}")
    metric_columns[1].metric("Churners", f"{churners:,}")
    metric_columns[2].metric("Churn rate", f"{churn_rate:.2f}%")
    metric_columns[3].metric(
        "Median balance",
        f"{median_balance:,.2f}",
        help="An account balance is not a profitability measure.",
    )
    metric_columns[4].metric(
        "Median estimated salary",
        f"{median_salary:,.2f}",
        help="Estimated salary is not bank revenue or customer lifetime value.",
    )

    st.subheader("Balance-group churn")
    balance_summary = summarize_churn(data, "BalanceGroup")
    chart_column, table_column = st.columns([1.5, 1])
    with chart_column:
        st.bar_chart(
            balance_summary,
            x="Segment",
            y="Churn rate (%)",
            color="#D45D5D",
            width="stretch",
        )
    with table_column:
        st.dataframe(
            format_summary(balance_summary)[
                ["Segment", "Customers", "Churners", "Churn rate (%)"]
            ],
            hide_index=True,
            width="stretch",
        )

    st.subheader("Estimated salary by churn status")
    profile = (
        financial_data.groupby(["BalanceGroup", "Exited"], observed=True)
        .agg(
            Customers=("Exited", "size"),
            Median_balance=("Balance", "median"),
            Median_estimated_salary=("EstimatedSalary", "median"),
        )
        .reset_index()
    )
    profile["Status"] = profile["Exited"].map({0: "Retained", 1: "Churned"})
    profile = profile.drop(columns="Exited").rename(
        columns={
            "Median_balance": "Median balance",
            "Median_estimated_salary": "Median estimated salary",
        }
    )
    st.dataframe(profile, hide_index=True, width="stretch")


def main() -> None:
    st.set_page_config(
        page_title="Bank Churn Explorer",
        page_icon="📊",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    st.title("European Bank Churn Explorer")
    st.caption("Interactive descriptive analysis of the prepared sample dataset")
    st.warning(
        "Sample data only — these results are illustrative, not validated findings "
        "about a real bank. Do not use them to make decisions about actual customers."
    )

    data = load_data()
    filtered_data = apply_filters(data)
    if filtered_data.empty:
        st.warning("No customers match all the selected sidebar filters.")
        st.info(
            "These filters are combined. Add another value to one or more sidebar "
            "filters, or set Activity status and Credit-card ownership to All."
        )
        st.caption(f"Showing 0 of {len(data):,} customers.")
        st.stop()

    st.caption(
        f"Showing {len(filtered_data):,} of {len(data):,} customers. "
        "Rates use the filtered customer count as the denominator."
    )
    render_kpis(filtered_data)
    overview_tab, segment_tab, financial_tab = st.tabs(
        ["Overview", "Segment analysis", "Financial profile"]
    )
    with overview_tab:
        render_overview(filtered_data)
    with segment_tab:
        render_segments(filtered_data)
    with financial_tab:
        render_financial_profile(filtered_data)
    st.caption(
        "All comparisons are descriptive associations, not causal effects. "
        "No customer identifiers or row-level records are displayed."
    )


main()
