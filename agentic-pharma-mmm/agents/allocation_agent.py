"""Allocation Agent tool boundary."""
from src.optimisation.allocate import optimise_allocation

def recommend_allocation(roi_table, budget=2_000_000, market="US"):
    return optimise_allocation(roi_table, budget=budget, market=market)
