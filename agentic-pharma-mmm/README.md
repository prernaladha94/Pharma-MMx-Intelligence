# Agentic Pharma MMx — Starter Codebase

A runnable starter implementation for the fictional Helix Therapeutics Brand A case study.

## What is implemented

- Synthetic monthly prescription, promotional, access and competition datasets.
- Deliberately planted HCP-ID mismatches, territory changes, mixed week conventions and EU DTC source violations.
- Adstock and saturation feature transformations.
- Baseline OLS MMM with chronological train/test evaluation.
- Removal-based channel contribution proxy and illustrative ROI assumptions.
- Constrained allocation prototype.
- Streamlit dashboard and deterministic no-LLM workflow.

## Important limitations

This is a **starter prototype**, not a validated commercial MMM. In particular:

- The synthetic DGP is illustrative and should be refined and documented.
- The ground-truth file is stored under `evaluation/`; the modelling pipeline must not read it.
- The current ROI values use illustrative cost/value assumptions.
- The current optimiser uses a concave illustrative response proxy, not fitted MMM response curves.
- Data-quality checks detect issues; a full remediation and approval workflow is not yet implemented.
- The current workflow is deterministic. LangGraph/LLM agents are intentionally not wired in until analytical tool contracts are stable.
- The panel OLS specification is a baseline. Consider fixed effects, clustered uncertainty, hierarchical modelling, identification checks and robust sensitivity analysis before making strong claims.

Never present synthetic outputs as real-world pharma estimates or recommendations.

## Setup

Python 3.10+ recommended.

```bash
python -m venv .venv
source .venv/bin/activate       # macOS/Linux
# .venv\Scripts\activate        # Windows

pip install -r requirements.txt
```

## Run the core pipeline

From the project root:

```bash
python run.py
```

This generates synthetic data, runs quality checks, builds features, fits a model, calculates illustrative ROI and runs the allocation prototype.

## Run the dashboard

```bash
streamlit run app/streamlit_app.py
```

Click **Generate synthetic data**, then **Run end-to-end analysis**.

## Run tests

```bash
pytest -q
```

## Project layout

```text
agents/                 Workflow orchestration
app/                    Streamlit UI
data/synthetic/         Generated source tables
data/processed/         Prepared modelling data
evaluation/             Offline synthetic ground truth
src/data_generation/    Synthetic DGP
src/data_quality/       Data-quality checks
src/feature_engineering Feature transformations
src/modelling/          MMM fitting and evaluation
src/roi/                Contribution and ROI calculations
src/optimisation/       Allocation prototype
tests/                  Unit tests
```

## Next implementation milestones

1. Improve the DGP and add explicit data dictionary and parameter documentation.
2. Add deterministic remediation with human approval for HCP mappings, calendars and territory history.
3. Improve MMM specification, time validation, uncertainty and parameter-recovery evaluation.
4. Derive response curves and marginal ROI from the fitted model.
5. Connect the optimiser to those response curves and add operational constraints.
6. Add LangGraph agents with typed tool inputs/outputs, retry policies, audit logs and human approval.
7. Expand the UI with scenario comparison and grounded conversational Q&A.

## Ground-truth isolation

`evaluation/ground_truth.json` is for offline evaluation only. Do not import it from `src/`, `agents/` or `app/`. Add CI checks to enforce this boundary before sharing the repository.
