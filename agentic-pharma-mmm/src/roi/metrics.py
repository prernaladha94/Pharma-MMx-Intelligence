import pandas as pd
import numpy as np

CHANNEL_FEATURES = {
    "Field force": "rep_calls_hill",
    "Samples": "samples_hill",
    "Speaker programmes": "speaker_programmes_hill",
    "HCP digital": "hcp_digital_hill",
    "DTC": "dtc_hill"
}

def calculate_channel_roi(df, model):
    """Removal-based model contribution proxy; costs are synthetic assumptions."""
    baseline_features = [
        "rep_calls_hill", "samples_hill", "speaker_programmes_hill",
        "hcp_digital_hill", "dtc_hill", "access_score",
        "promotion_access_interaction", "prior_authorisation",
        "competitor_launch", "generic_entry", "month_number",
        "month_sin", "month_cos", "decile"
    ]
    sample = df.copy()
    X_all = sample[baseline_features].copy()
    X_all = __import__("statsmodels.api", fromlist=["add_constant"]).add_constant(
        X_all, has_constant="add"
    )
    full_prediction = model.predict(X_all)
    assumptions = {
        "Field force": (450000, 300.0),
        "Samples": (180000, 300.0),
        "Speaker programmes": (220000, 300.0),
        "HCP digital": (250000, 300.0),
        "DTC": (300000, 300.0)
    }
    rows = []
    for channel, feature in CHANNEL_FEATURES.items():
        counterfactual = sample[baseline_features].copy()
        counterfactual[feature] = 0
        if channel == "Field force":
            counterfactual["promotion_access_interaction"] = 0
        X_cf = __import__("statsmodels.api", fromlist=["add_constant"]).add_constant(
            counterfactual, has_constant="add"
        )
        incremental_nbrx = float((full_prediction - model.predict(X_cf)).sum())
        cost, value_per_rx = assumptions[channel]
        incremental_value = max(0, incremental_nbrx) * value_per_rx
        roi = (incremental_value - cost) / cost
        rows.append({
            "channel": channel, "estimated_incremental_nbrx": incremental_nbrx,
            "assumed_cost": cost, "assumed_value_per_incremental_rx": value_per_rx,
            "estimated_incremental_value": incremental_value, "roi": roi
        })
    return pd.DataFrame(rows)
