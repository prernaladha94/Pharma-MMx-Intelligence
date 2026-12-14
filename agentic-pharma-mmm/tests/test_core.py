from src.feature_engineering.build_features import adstock, hill_saturation
import numpy as np

def test_adstock_carryover():
    result = adstock([1, 0, 0], 0.5)
    assert np.allclose(result, [1, 0.5, 0.25])

def test_hill_saturation_bounded():
    result = hill_saturation([0, 1, 100], half_saturation=3)
    assert result[0] == 0
    assert 0 < result[1] < 1
    assert result[2] < 1
