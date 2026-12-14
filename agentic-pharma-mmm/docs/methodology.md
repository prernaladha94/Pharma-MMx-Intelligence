# Analytical methodology and caveats

## Synthetic outcomes

The data generator creates a panel at month × market × territory × HCP × specialty × decile. It introduces baseline HCP/territory potential, seasonality, promotional activity, access, competition and generic entry.

This is an educational DGP, not a calibrated representation of a real medicine or market.

## Feature transformations

Adstock is calculated recursively:

`A[t] = X[t] + decay * A[t-1]`

The Hill transformation is:

`Hill(x) = x^shape / (half_saturation^shape + x^shape)`

Channel-specific decay and saturation should be estimated or selected through controlled experiments in a more complete MMM.

## Model

The starter uses OLS with a chronological train/test split. It is intended to prove that the end-to-end pipeline executes. It is not yet a final MMM specification.

Recommended next improvements:
- territory, market and HCP-segment effects;
- robust or clustered standard errors;
- stronger time-series controls and residual diagnostics;
- regularisation or Bayesian priors for correlated channels;
- time-based rolling-origin validation;
- response-curve uncertainty;
- explicit identification and endogeneity analysis;
- synthetic parameter-recovery tests using ground truth only in offline evaluation.

## ROI

The starter's removal-based contribution is a simple counterfactual proxy. With nonlinear models and correlated channels, removal order can affect attribution. Document the convention or implement Shapley-style decomposition.

The per-prescription contribution and channel costs are illustrative assumptions. They are not actual pharmaceutical economics and should be replaced by market-specific net contribution assumptions.

## Optimisation

The current optimiser uses a concave illustrative response proxy. It is not yet connected to fitted MMM response curves. The next version should optimise over model-derived response curves, with uncertainty and operational constraints.

## Caution

Do not present synthetic results as real-world estimates, causal effects, financial forecasts or actual brand recommendations.
