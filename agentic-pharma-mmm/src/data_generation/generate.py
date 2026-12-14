from pathlib import Path
import numpy as np
import pandas as pd
import json

ROOT = Path(__file__).resolve().parents[2]
SYNTH = ROOT / "data" / "synthetic"
RAW = ROOT / "data" / "raw"
EVAL = ROOT / "evaluation"

CHANNELS = ["rep_calls", "samples", "speaker_programmes", "hcp_digital", "dtc"]

def _adstock(x, decay):
    out = np.zeros_like(x, dtype=float)
    for i, value in enumerate(x):
        out[i] = value + (decay * out[i-1] if i else 0)
    return out

def generate_all(seed=42):
    rng = np.random.default_rng(seed)
    SYNTH.mkdir(parents=True, exist_ok=True)
    RAW.mkdir(parents=True, exist_ok=True)
    EVAL.mkdir(parents=True, exist_ok=True)

    months = pd.date_range("2024-01-01", periods=36, freq="MS")
    markets = ["US", "EU"]
    specialties = ["Primary Care", "Internal Medicine", "Endocrinology"]
    deciles = range(1, 11)
    records, promo_records, access_records, competition_records = [], [], [], []
    truth = {
        "rep_calls_beta": 0.30, "samples_beta": 0.12,
        "speaker_beta": 0.18, "digital_beta": 0.24, "dtc_beta": 0.16,
        "rep_adstock": 0.55, "digital_adstock": 0.45,
        "hill_half_saturation": 3.0, "generic_entry_month": 19
    }

    for market in markets:
        for territory_num in range(1, 13):
            territory = f"{market}-T{territory_num:02d}"
            territory_effect = rng.normal(0, 2.5)
            for specialty in specialties:
                for decile in deciles:
                    hcp_potential = (11-decile) * 1.2 + rng.uniform(0.5, 2.0)
                    prev_trx = 0
                    rep_series = rng.poisson(2 + (11-decile)*0.25, len(months)).astype(float)
                    digital_series = rng.gamma(2, 1.2, len(months))
                    rep_ads = _adstock(rep_series, truth["rep_adstock"])
                    digital_ads = _adstock(digital_series, truth["digital_adstock"])
                    for m_idx, month in enumerate(months):
                        rep_calls = rep_series[m_idx]
                        samples = rng.poisson(1.2 + (11-decile)*0.12)
                        speakers = rng.poisson(0.12 + (11-decile)*0.025)
                        digital = digital_series[m_idx]
                        dtc = rng.gamma(2.0, 1.5) if market == "US" else 0.0
                        # A small, deliberately planted EU DTC source error.
                        if market == "EU" and rng.random() < 0.015:
                            dtc = float(rng.uniform(1, 5))
                        access_tier = int(rng.choice([1, 2, 3], p=[0.55, 0.30, 0.15]))
                        pa = int(access_tier == 3)
                        access_score = {1: 1.0, 2: 0.75, 3: 0.45}[access_tier]
                        competitor_launch = int(m_idx == 11)
                        generic_entry = int(m_idx >= 18)
                        access_restriction = int(territory_num in [3, 8] and 14 <= m_idx <= 20)
                        realigned_territory = territory
                        if m_idx >= 17 and territory_num in [2, 7]:
                            realigned_territory = f"{market}-R{territory_num:02d}"
                        trend = 0.10 * m_idx
                        seasonality = 1.8 * np.sin(2*np.pi*m_idx/12)
                        promo = (
                            truth["rep_calls_beta"] * np.log1p(rep_ads[m_idx]) +
                            truth["samples_beta"] * np.log1p(samples) +
                            truth["speaker_beta"] * np.log1p(speakers) +
                            truth["digital_beta"] * np.log1p(digital_ads[m_idx]) +
                            (truth["dtc_beta"] * np.log1p(dtc) if market == "US" else 0)
                        )
                        saturation = 1.0 / (1.0 + 0.10 * max(rep_ads[m_idx]-12, 0))
                        access_interaction = promo * access_score * (1 - 0.45*access_restriction)
                        generic_impact = -2.2 if generic_entry else 0
                        competitor_impact = -0.8 if competitor_launch else 0
                        mean_nbrx = max(1.0, 7 + hcp_potential*0.55 + territory_effect +
                                        trend + seasonality + access_interaction*saturation +
                                        generic_impact + competitor_impact + rng.normal(0, 1.2))
                        nbrx = int(rng.poisson(mean_nbrx))
                        n_rx = int(max(nbrx, nbrx + rng.poisson(2.5)))
                        trx = int(max(n_rx, n_rx + rng.poisson(8 + hcp_potential*0.35)))
                        hcp_id = f"{market}-{territory_num:02d}-{specialty[:2].upper()}-{decile:02d}"
                        crm_id = hcp_id if rng.random() > 0.08 else f"CRM-{hcp_id}"
                        # Friday/Sunday source calendar convention indicator.
                        week_convention = "Friday" if (m_idx + territory_num) % 2 else "Sunday"
                        records.append({
                            "month": month, "market": market, "territory_id": realigned_territory,
                            "source_territory_id": territory, "hcp_id": hcp_id,
                            "specialty": specialty, "decile": decile,
                            "NBRx": nbrx, "NRx": n_rx, "TRx": trx,
                            "crm_hcp_id": crm_id, "week_convention": week_convention
                        })
                        promo_records.append({
                            "month": month, "market": market, "territory_id": realigned_territory,
                            "hcp_id": hcp_id, "specialty": specialty, "decile": decile,
                            "rep_calls": rep_calls, "samples": samples,
                            "speaker_programmes": speakers, "hcp_digital": digital,
                            "dtc": dtc, "rep_fte": max(0.5, 1.0 + rng.normal(0, 0.08)),
                            "rep_access_restriction": access_restriction
                        })
                        access_records.append({
                            "month": month, "market": market, "territory_id": realigned_territory,
                            "hcp_id": hcp_id, "specialty": specialty, "decile": decile, "formulary_tier": access_tier,
                            "prior_authorisation": pa, "access_score": access_score
                        })
                        competition_records.append({
                            "month": month, "market": market, "territory_id": realigned_territory,
                            "competitor_launch": competitor_launch, "generic_entry": generic_entry
                        })

    rx = pd.DataFrame(records)
    promo = pd.DataFrame(promo_records)
    access = pd.DataFrame(access_records)
    comp = pd.DataFrame(competition_records).drop_duplicates(
        ["month", "market", "territory_id"]
    )
    # A small number of restated records are retained in a separate audit file.
    restated = rx.sample(frac=0.002, random_state=seed).copy()
    restated["NBRx_original"] = restated["NBRx"]
    restated["NBRx"] = (restated["NBRx"] + 2).astype(int)
    restated["restatement_version"] = 2

    rx.to_csv(SYNTH / "prescription.csv", index=False)
    promo.to_csv(SYNTH / "promotional_activity.csv", index=False)
    access.to_csv(SYNTH / "market_access.csv", index=False)
    comp.to_csv(SYNTH / "competition.csv", index=False)
    restated.to_csv(RAW / "prescription_restatements.csv", index=False)
    # Ground truth is isolated under evaluation and is not read by the pipeline.
    (EVAL / "ground_truth.json").write_text(json.dumps(truth, indent=2))
    return {"prescription": rx, "promotion": promo, "access": access, "competition": comp}

if __name__ == "__main__":
    generate_all()
    print(f"Synthetic data written to {SYNTH}")
