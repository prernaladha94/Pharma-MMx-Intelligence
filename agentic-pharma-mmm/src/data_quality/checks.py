from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "synthetic"

def run_quality_checks():
    rx = pd.read_csv(DATA / "prescription.csv")
    promo = pd.read_csv(DATA / "promotional_activity.csv")
    checks = []
    checks.append(("Prescription rows", len(rx), "INFO"))
    checks.append(("Duplicate prescription keys",
                   int(rx.duplicated(["month","market","hcp_id"]).sum()), "CHECK"))
    checks.append(("Missing NBRx values", int(rx["NBRx"].isna().sum()), "CHECK"))
    checks.append(("CRM/HCP ID mismatches",
                   int((rx["crm_hcp_id"] != rx["hcp_id"]).sum()), "WARNING"))
    eu_dtc = promo.loc[promo["market"] == "EU", "dtc"].sum()
    checks.append(("EU DTC exposure (must be zero after remediation)",
                   round(float(eu_dtc), 2), "CRITICAL" if eu_dtc > 0 else "PASS"))
    checks.append(("Distinct week conventions",
                   int(rx["week_convention"].nunique()), "WARNING"))
    checks.append(("Territory IDs after realignment",
                   int(rx.loc[rx["month"] >= "2025-06-01", "territory_id"].nunique()), "INFO"))
    return pd.DataFrame(checks, columns=["check", "result", "status"])
