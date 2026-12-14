# Architecture

## Layered design

- **Presentation:** Streamlit dashboard and conversational entry point.
- **Orchestration:** deterministic workflow router initially; LangGraph can be introduced after tool contracts are stable.
- **Agent/tool layer:** data-quality, preparation, modelling, interpretation and allocation tools.
- **Analytics:** Python/pandas transformations, statsmodels model, ROI calculations and SciPy optimiser.
- **Data:** synthetic CSV inputs, processed modelling table, outputs and isolated evaluation ground truth.

## Trust boundaries

1. The LLM must not calculate prescription forecasts, ROI or allocations itself.
2. All numerical answers must come from analytical tools.
3. Compliance constraints (for example EU DTC prohibition in this exercise) are enforced in code.
4. Data corrections require explicit policy and, in a production design, human approval.
5. `evaluation/ground_truth.json` is offline-only and must not be imported by production code.
6. Log tool inputs, outputs, model version, dataset version and approvals.

## Agent adoption path

The starter is deliberately deterministic and runs without an API key. Add LangGraph as a router around typed tools only after each service has tests and stable schemas. A suitable graph would route:
- data-quality requests to quality checks;
- data-preparation requests to approved remediation tools;
- modelling requests to model fitting;
- interpretation requests to model/ROI outputs;
- allocation requests to the optimiser;
- general business questions to a grounded answer composer.

Do not allow agents to execute arbitrary Python or silently alter source data.
