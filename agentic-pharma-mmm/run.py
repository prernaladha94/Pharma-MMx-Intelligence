from pathlib import Path
import subprocess
import sys

from src.data_generation.generate import generate_all
from src.data_quality.checks import run_quality_checks
from src.feature_engineering.build_features import build_modeling_table
from src.modelling.fit import fit_and_evaluate
from src.roi.metrics import calculate_channel_roi
from src.optimisation.allocate import optimise_allocation

def main():
    generate_all()
    quality = run_quality_checks()
    print("\nDATA QUALITY SUMMARY")
    print(quality.to_string(index=False))

    modeling = build_modeling_table()
    modeling.to_csv("data/processed/modeling_table.csv", index=False)

    results = fit_and_evaluate(modeling)
    print("\nMODEL METRICS")
    print(results["metrics"])

    roi = calculate_channel_roi(modeling, results["model"])
    roi.to_csv("outputs/channel_roi.csv", index=False)
    print("\nCHANNEL ROI")
    print(roi.to_string(index=False))

    allocation = optimise_allocation(roi)
    allocation.to_csv("outputs/allocation.csv", index=False)
    print("\nALLOCATION")
    print(allocation.to_string(index=False))

    print("\nCore pipeline complete. Start the UI with: streamlit run app/streamlit_app.py")

if __name__ == "__main__":
    main()
