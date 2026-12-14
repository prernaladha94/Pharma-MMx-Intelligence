"""Grounded business-answer boundary.

A production LLM can call typed analytical tools and verbalise their outputs.
Do not let the LLM invent metrics or calculate financial values.
"""
def format_analysis_summary(metrics, roi_table, allocation_table):
    return {
        "model_metrics": metrics,
        "channel_roi": roi_table.to_dict(orient="records"),
        "allocation": allocation_table.to_dict(orient="records"),
        "disclaimer": "Synthetic demonstration outputs; not real-world estimates."
    }
