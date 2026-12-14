"""Interpretation Agent tool boundary."""
from src.roi.metrics import calculate_channel_roi

def interpret_channels(modeling_table, fitted_model):
    return calculate_channel_roi(modeling_table, fitted_model)
