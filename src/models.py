# LR and RF: watershed features -> NO3, same idea as Dr. Pavlik (2014).
# LR is the baseline, RF is the comparison (not automatically better)

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

# predictors + month for seasonality
FEATURES = [
    "agri_pct",
    "forest_pct",
    "urban_pct",
    "mean_slope_deg",
    "catchment_area_km2",
    "dist_to_settlement_km",
    "month",
]
TARGET = "value_mg_l"


def prepare_model_table(merged):
    # one row = one measurement
    df = merged.copy()
    df["month"] = df["date"].dt.month
    return df[["station_id", "basin"] + FEATURES + [TARGET]].dropna()


def train_model(df, model_name, test_size=0.25, random_state=42):
    # returns (model, dict with metrics and test predictions)
    X = df[FEATURES]
    y = df[TARGET]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state
    )

    if model_name == "Linear Regression":
        model = LinearRegression()
    else:
        model = RandomForestRegressor(
            n_estimators=200, random_state=random_state
        )

    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)

    results = {
        "r2": r2_score(y_test, y_pred),
        "rmse": float(np.sqrt(mean_squared_error(y_test, y_pred))),
        "mae": mean_absolute_error(y_test, y_pred),
        "y_test": y_test,
        "y_pred": y_pred,
        "n_train": len(X_train),
        "n_test": len(X_test),
    }

    # coefficients for LR, importances for RF
    if model_name == "Linear Regression":
        results["importance"] = pd.Series(model.coef_, index=FEATURES)
        results["importance_label"] = "Coefficient"
    else:
        results["importance"] = pd.Series(
            model.feature_importances_, index=FEATURES
        )
        results["importance_label"] = "Feature importance"

    return model, results
