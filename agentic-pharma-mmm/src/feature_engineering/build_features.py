from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "synthetic"

def adstock(series, decay):
    values = np.asarray(series, dtype=float)
    result = np.zeros(len(values))
    for i, value in enumerate(values):
        result[i] = value + (decay * result[i-1] if i else 0)
    return result

def hill_saturation(series, half_saturation=3.0, shape=1.0):
    x = np.maximum(np.asarray(series, dtype=float), 0)
    numerator = np.power(x, shape)
    return numerator / (np.power(half_saturation, shape) + numerator + 1e-12)

def build_modeling_table():
    rx = pd.read_csv(DATA / "prescription.csv", parse_dates=["month"])
    promo = pd.read_csv(DATA / "promotional_activity.csv", parse_dates=["month"])
    access = pd.read_csv(DATA / "market_access.csv", parse_dates=["month"])
    comp = pd.read_csv(DATA / "competition.csv", parse_dates=["month"])
    keys = ["month", "market", "territory_id", "hcp_id", "specialty", "decile"]
    df = rx.merge(promo, on=keys, how="left", validate="one_to_one")
    df = df.merge(access, on=keys, how="left", validate="one_to_one")
    df = df.merge(comp, on=["month","market","territory_id"], how="left")
    df = df.sort_values(["market","territory_id","hcp_id","month"]).reset_index(drop=True)

    group_cols = ["market", "territory_id", "hcp_id"]
    for col, decay in [("rep_calls", 0.55), ("hcp_digital", 0.45),
                       ("samples", 0.25), ("speaker_programmes", 0.35),
                       ("dtc", 0.45)]:
        df[f"{col}_adstock"] = df.groupby(group_cols)[col].transform(
            lambda s: adstock(s, decay)
        )
        df[f"{col}_hill"] = hill_saturation(df[f"{col}_adstock"].values, 3.0)

    df["month_number"] = (df["month"].dt.year - 2024) * 12 + df["month"].dt.month - 1
    df["month_sin"] = np.sin(2*np.pi*df["month"].dt.month/12)
    df["month_cos"] = np.cos(2*np.pi*df["month"].dt.month/12)
    df["promotion_access_interaction"] = df["rep_calls_hill"] * df["access_score"]
    # Never silently interpret EU DTC as valid activity; flag it and exclude from the model.
    df["eu_dtc_violation"] = ((df["market"] == "EU") & (df["dtc"] > 0)).astype(int)
    df.loc[df["market"] == "EU", "dtc_hill"] = 0.0
    df["dtc_hill"] = df["dtc_hill"].fillna(df["dtc_hill"])
    return df
