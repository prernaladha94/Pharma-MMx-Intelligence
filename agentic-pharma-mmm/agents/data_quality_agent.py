"""Data Quality Agent tool boundary. LLM reasoning can be added above this deterministic tool."""
from src.data_quality.checks import run_quality_checks

def inspect_data():
    return run_quality_checks()
