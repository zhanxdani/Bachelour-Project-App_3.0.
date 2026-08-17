# Risk classes by mean NO3: <10 Low, 10-20 Moderate, >20 High (mg/L).
# Demo thresholds only (EU Nitrates Directive limit is 50 mg/L for
# drinking water), for real data they must be justified from literature.

LOW_MAX = 10.0
MODERATE_MAX = 20.0

RISK_COLORS = {
    "Low": "#2ecc71",
    "Moderate": "#f39c12",
    "High": "#e74c3c",
}


def risk_category(mean_no3):
    if mean_no3 < LOW_MAX:
        return "Low"
    if mean_no3 <= MODERATE_MAX:
        return "Moderate"
    return "High"


def add_risk_column(df, value_col="value_mg_l"):
    # returns station_id, mean_no3, risk
    agg = (
        df.groupby("station_id")[value_col]
        .mean()
        .round(2)
        .reset_index()
        .rename(columns={value_col: "mean_no3"})
    )
    agg["risk"] = agg["mean_no3"].apply(risk_category)
    return agg
