"""Modelling Agent tool boundary."""
from src.modelling.fit import fit_and_evaluate

def build_model(modeling_table):
    return fit_and_evaluate(modeling_table)
