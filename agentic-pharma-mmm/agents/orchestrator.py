"""Minimal deterministic workflow router.

The prototype deliberately supports no-LLM mode. Add an LLM-backed LangGraph
router only after each analytical tool has stable input/output contracts.
"""
from src.data_quality.checks import run_quality_checks
from src.feature_engineering.build_features import build_modeling_table
from src.modelling.fit import fit_and_evaluate
from src.roi.metrics import calculate_channel_roi
from src.optimisation.allocate import optimise_allocation

def run_full_analysis():
    quality = run_quality_checks()
    modeling = build_modeling_table()
    model_result = fit_and_evaluate(modeling)
    roi = calculate_channel_roi(modeling, model_result["model"])
    allocation = optimise_allocation(roi)
    return {
        "quality": quality,
        "model_metrics": model_result["metrics"],
        "predictions": model_result["predictions"],
        "roi": roi,
        "allocation": allocation
    }
