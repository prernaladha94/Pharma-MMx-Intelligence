from pathlib import Path
import pandas as pd
import numpy as np
import statsmodels.api as sm
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

FEATURES = [
    "rep_calls_hill", "samples_hill", "speaker_programmes_hill",
    "hcp_digital_hill", "dtc_hill", "access_score",
    "promotion_access_interaction", "prior_authorisation",
    "competitor_launch", "generic_entry", "month_number",
    "month_sin", "month_cos", "decile"
]

def fit_and_evaluate(df):
    data = df.dropna(subset=["NBRx"] + FEATURES).copy()
    train = data[data["month"] <= "2025-12-01"]
    valid = data[(data["month"] > "2025-12-01") & (data["month"] <= "2026-06-01")]
    test = data[data["month"] > "2026-06-01"]
    if train.empty or valid.empty or test.empty:
        raise ValueError("Expected non-empty chronological train/validation/test partitions.")
    X_train = sm.add_constant(train[FEATURES], has_constant="add")
    model = sm.OLS(train["NBRx"].astype(float), X_train).fit()
    X_test = sm.add_constant(test[FEATURES], has_constant="add")
    pred = model.predict(X_test)
    metrics = {
        "MAE": float(mean_absolute_error(test["NBRx"], pred)),
        "RMSE": float(np.sqrt(mean_squared_error(test["NBRx"], pred))),
        "R2": float(r2_score(test["NBRx"], pred))
    }
    predictions = test[["month","market","territory_id","hcp_id","NBRx"]].copy()
    predictions["predicted_NBRx"] = pred.values
    return {"model": model, "metrics": metrics, "predictions": predictions,
            "test": test, "features": FEATURES}
