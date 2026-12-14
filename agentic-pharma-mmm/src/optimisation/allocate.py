import numpy as np
import pandas as pd
from scipy.optimize import minimize

CHANNELS = ["Field force", "Samples", "Speaker programmes", "HCP digital", "DTC"]

def optimise_allocation(roi_table, budget=2_000_000, market="US"):
    """Illustrative constrained allocation using a concave response proxy.

    Replace the proxy parameters with response curves and costs estimated from
    the fitted MMM before presenting results as model-derived recommendations.
    """
    base_returns = {
        "Field force": 1.15, "Samples": 0.75,
        "Speaker programmes": 0.95, "HCP digital": 1.35, "DTC": 0.70
    }
    caps = np.array([650_000, 250_000, 350_000, 850_000,
                     0 if market == "EU" else 500_000], dtype=float)
    lower = np.array([100_000, 0, 0, 100_000, 0], dtype=float)
    if market == "EU":
        lower[-1] = 0
    scale = np.array([300_000, 150_000, 180_000, 400_000, 250_000], dtype=float)
    returns = np.array([base_returns[c] for c in CHANNELS])

    def objective(x):
        # Concave utility approximates diminishing marginal returns.
        return -float(np.sum(returns * scale * np.log1p(x / scale)))

    constraints = [{"type": "ineq", "fun": lambda x: budget - np.sum(x)}]
    result = minimize(objective, x0=np.minimum(caps, budget/len(CHANNELS)),
                      method="SLSQP", bounds=list(zip(lower, caps)),
                      constraints=constraints)
    if not result.success:
        raise RuntimeError(f"Allocation solver failed: {result.message}")
    return pd.DataFrame({
        "channel": CHANNELS,
        "recommended_budget": result.x,
        "market": market,
        "solver_status": result.message
    })
