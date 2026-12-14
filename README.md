# Agentic Marketing Mix for Pharma --- Case Study Strategy

## 1. Executive summary

Build an enterprise-style **Agentic Marketing Mix (MMx) Intelligence
platform** for a fictional pharmaceutical brand. The platform should
help brand teams move from fragmented promotional and prescription data
to explainable investment decisions.

The solution combines:

1.  A realistic synthetic pharma dataset.
2.  A reproducible data-quality and preparation pipeline.
3.  A genuine statistical Marketing Mix Model (MMM).
4.  Channel contribution, ROI and marginal ROI calculations.
5.  A constrained budget-allocation engine.
6.  A multi-agent workflow that orchestrates analysis and explains
    results in natural language.

**Core design principle:** agents should handle ambiguity, orchestration
and interpretation. Statistical estimation, financial calculations,
compliance checks and constrained optimisation should remain
deterministic, testable and auditable.

The goal is not to build a chatbot with several agent labels. It is to
demonstrate a credible pharma analytics workflow in which agents invoke
reliable analytical services.

------------------------------------------------------------------------

## 2. Business problem and MMx lifecycle

A pharma brand team needs to answer five recurring questions:

  -----------------------------------------------------------------------
  Business question                   Platform capability
  ----------------------------------- -----------------------------------
  What happened?                      Understand prescription trends and
                                      promotional performance.

  Why did it happen?                  Estimate the contribution of
                                      promotion, access, competition and
                                      market events.

  What is working?                    Calculate channel contribution, ROI
                                      and marginal ROI.

  What should we do next?             Recommend a feasible promotional
                                      resource allocation.

  What if circumstances change?       Simulate alternative budget and
                                      market scenarios.
  -----------------------------------------------------------------------

### End-to-end workflow

1.  **Data ingestion:** CRM, prescription data, samples, speaker
    programmes, HCP digital, DTC, market access and competitive
    intelligence.
2.  **Data quality and preparation:** reconciliation, HCP mapping,
    calendar alignment, territory mapping, restatements and feature
    engineering.
3.  **MMM modelling:** baseline, promotional response, access effects,
    interactions and validation.
4.  **Business interpretation:** channel contribution, ROI, marginal ROI
    and scenario simulations.
5.  **Constrained allocation:** budget, field capacity, call frequency,
    samples, speaker caps and market restrictions.
6.  **Conversational interface:** users ask questions, compare scenarios
    and receive recommendations grounded in analytical outputs.

------------------------------------------------------------------------

## 3. Brand selection

### Recommended primary implementation: Brand A --- Mature Primary Care

Brand A is the strongest choice for a focused end-to-end prototype
because it provides a useful combination of:

-   Established promotional history.
-   Heavy field-force activity.
-   US DTC activity and an EU market where DTC must be prohibited.
-   A mature brand with potential promotional saturation.
-   Generic entry expected in approximately 18 months.
-   Opportunities to demonstrate territory, HCP and market-access
    differences.

Design the data model so it could support all three brands, but fully
implement Brand A. This demonstrates extensibility without spreading the
prototype too thinly.

Brand B's specialty-market characteristics---prior authorisation, copay
cards and patient support---can inform future extensions. Brand C's
launch, KOL, congress and new-indication dynamics can also be documented
as future use cases.

------------------------------------------------------------------------

## 4. Synthetic data design

Do not generate independent random numbers and fit a model to them.
Build a synthetic **data-generating process (DGP)** that mimics
plausible commercial behaviour. The generator should plant known effects
and data-quality issues so the pipeline can be evaluated.

### 4.1 Proposed data dimensions

  Dimension         Proposed design
  ----------------- -------------------------------------------------
  Brand             Brand A
  Geography         US and one fictional EU market
  Period            January 2024 -- December 2026
  Frequency         Monthly
  Territories       24 (12 per market)
  HCP specialties   Primary care, internal medicine, endocrinology
  HCP deciles       1--10
  Outcomes          NBRx, NRx, TRx
  Data grain        Market × territory × specialty × decile × month

This creates:

`24 territories × 3 specialties × 10 deciles × 36 months = 25,920 observations`

The HCP-level source tables can be more granular; the modelling table
can be aggregated to the selected panel grain.

### 4.2 Suggested source tables

  -----------------------------------------------------------------------
  Dataset                             Important fields
  ----------------------------------- -----------------------------------
  Prescription                        Month, market, territory, HCP ID,
                                      specialty, decile, NBRx, NRx, TRx

  Field force                         Rep ID, calls, call duration, FTE,
                                      tenure, working days, access
                                      restrictions

  Sampling                            Sample quantity, sample cost, HCP,
                                      territory, month

  Speaker programmes                  Programme count, attendees, cost,
                                      topic, HCP segment

  Digital                             Emails, impressions, engagement,
                                      clicks, website visits

  DTC                                 Spend, impressions, reach, market,
                                      month

  Market access                       Formulary tier, prior-authorisation
                                      requirement, coverage

  Patient support                     Enrolments, copay utilisation,
                                      programme activity

  Competition                         Competitor promotion, competitor
                                      launch, generic entry

  Territory                           Territory ID, effective dates,
                                      historical-to-current mapping

  HCP mapping                         CRM HCP ID, prescription HCP ID,
                                      crosswalk status

  Calendar                            Week start, week ending, fiscal
                                      month, reporting month
  -----------------------------------------------------------------------

Additional useful variables include congress attendance, KOL engagement,
rep tenure, HCP access restrictions, channel costs, seasonality,
holidays and territory potential.

### 4.3 Build realistic relationships into the DGP

#### Promotional carryover (adstock)

Promotional effects can persist after the activity occurs.

`A_t = X_t + λ × A_(t-1)`

-   `X_t`: current promotional activity.
-   `λ`: carryover parameter.
-   `A_t`: adstocked promotional activity.

Use channel-specific carryover parameters rather than assuming every
channel has the same decay.

#### Diminishing returns (saturation)

Increasing promotional activity does not produce proportionate
incremental prescriptions.

A simple Hill-style saturation function is:

`Hill(x) = x^s / (K^s + x^s)`

-   `K`: half-saturation point.
-   `s`: curve-shape parameter.

This allows the model to represent diminishing returns at higher levels
of activity.

#### Access × promotion interaction

Promotional effectiveness depends on whether an HCP can practically
prescribe the product.

`Effect = β1 × Promotion + β2 × Access + β3 × Promotion × Access`

For example, promotion may have a stronger estimated response under
favourable formulary access and a weaker response where access is
restrictive.

#### Rep targeting bias

Reps may prioritise HCPs with historically high prescription volume or
high deciles. Make rep calls correlated with prior prescribing and HCP
potential.

This creates a realistic challenge: a positive association between calls
and prescriptions does not by itself prove that calls caused the
prescription increase.

#### Market events

Include: - Generic entry around month 19. - Competitor launches. -
Formulary tier changes. - Rep-access restrictions in selected
territories. - Territory realignment. - Seasonal effects and
market-level trends.

### 4.4 Plant detectable data-quality issues

  --------------------------------------------------------------------------
  Planted issue           Implementation          Expected detection
  ----------------------- ----------------------- --------------------------
  Territory realignment   Territory boundaries or Mapping discontinuity and
                          assignments change in   historical mapping
                          month 18                requirement

  CRM vs prescription HCP Some source systems use Unmatched-ID report and
  mismatch                different HCP           crosswalk requirement
                          identifiers             

  Friday vs Sunday weeks  Source systems use      Calendar alignment warning
                          different week-ending   
                          conventions             

  Restatements            Previously reported     Restatement audit and
                          prescription records    version history
                          are revised             

  Missing data            Selected digital or CRM Completeness report
                          observations are absent 

  Duplicate records       Duplicate HCP-month     Duplicate detection
                          activity rows           

  Invalid DTC geography   Erroneous EU DTC        Regulatory/business-rule
                          exposure is inserted    violation
  --------------------------------------------------------------------------

Do not automatically treat missing observations as zero. An observed
zero and a missing record have different meanings.

### 4.5 Keep ground truth separate

Suggested layout:

``` text
data/
  raw/
  processed/
  synthetic/
    prescription.csv
    promotional_activity.csv
    market_access.csv
    competition.csv

evaluation/
  ground_truth.json
```

The ground-truth file should contain the true synthetic parameters and
be used only by an offline evaluation utility. The data pipeline and
model-fitting code must never read it.

Enforce this separation with tests and code review. Do not include
ground-truth values in prompts, model features or agent-accessible
tools.

------------------------------------------------------------------------

## 5. Agentic architecture

Use a central orchestrator with six specialised agents. Each agent
should have a clear responsibility, approved tools, structured inputs
and outputs, and defined failure handling.

### 5.1 Proposed agents

  -----------------------------------------------------------------------
  Agent                   Responsibility          Tools/services
  ----------------------- ----------------------- -----------------------
  Data Quality Agent      Profile data, detect    pandas, SQL, validation
                          anomalies and report    rules
                          reconciliation issues   

  Data Preparation Agent  Orchestrate approved    Python ETL, mapping
                          cleaning and            services
                          feature-preparation     
                          steps                   

  Modelling Agent         Configure and initiate  MMM service, experiment
                          controlled model        tracking
                          experiments             

  Model Interpretation    Explain channel         Validated model and
  Agent                   contribution, ROI and   analytics outputs
                          marginal ROI            

  Allocation Agent        Translate requests into Optimisation engine
                          constrained             
                          optimisation problems   

  Business Analyst Agent  Answer natural-language Tool calling,
                          questions using         orchestration
                          validated results       
  -----------------------------------------------------------------------

### 5.2 Agent responsibilities

**Data Quality Agent** 1. Inspect quality reports. 2. Identify missing
observations and duplicates. 3. Detect HCP identifier mismatches. 4.
Identify calendar misalignment. 5. Flag territory realignment and
restatements. 6. Produce a report with issue, severity, affected
records, business impact, recommended resolution and approval
requirement.

The agent should not silently modify source data.

**Data Preparation Agent** - Orchestrate HCP reconciliation. - Apply
approved territory mapping. - Standardise calendars. - Aggregate data to
the modelling grain. - Create adstock, saturation and interaction
features. - Record transformations and lineage.

The agent selects and invokes tested Python functions; it should not
invent transformations through unrestricted code generation.

**Modelling Agent** 1. Check data readiness. 2. Select an approved
dataset. 3. Configure candidate model specifications. 4. Invoke the
modelling service. 5. Compare model results and diagnostics. 6.
Recommend a model for analyst review.

It must not keep changing parameters until it obtains a desirable
result. Model-selection rules and validation windows should be
controlled.

**Model Interpretation Agent** - Explain channel contribution and
response. - Compare markets and HCP segments. - Explain differences in
access and competitive conditions. - Report ROI and marginal ROI. -
Include uncertainty and caveats. - Distinguish estimated association
from proven causality.

**Allocation Agent** - Parse the business objective and constraints. -
Call the mathematical optimisation service. - Return the recommended
allocation and feasibility diagnostics. - Explain binding constraints
and trade-offs. - Request approval where required.

**Business Analyst Agent** Provide a conversational interface for
questions such as: - Which channels drive incremental NBRx? - Why does
ROI differ across territories? - What happens if field-force investment
is reduced by 10%? - Which channels are approaching saturation? - What
is the impact of an additional \$500,000 in digital? - What is the
recommended allocation next quarter?

The agent should retrieve analytical outputs rather than generate
numerical answers from its language model.

### 5.3 Where agents should and should not be used

  -----------------------------------------------------------------------
  MMx activity            Agent involvement       Rationale
  ----------------------- ----------------------- -----------------------
  Data-quality            High                    Investigation and issue
  investigation                                   summarisation benefit
                                                  from reasoning.

  Data reconciliation     Medium                  Agents can recommend
                                                  mappings; deterministic
                                                  rules execute them.

  Feature engineering     Medium                  Agents select approved
                                                  transformations; Python
                                                  implements them.

  Model fitting           Low                     Statistical estimation
                                                  should be deterministic
                                                  and reproducible.

  Hyperparameter          Medium                  Agents can orchestrate
  experimentation                                 controlled experiments.

  Model validation        Medium                  Agents explain
                                                  diagnostics; metrics
                                                  and acceptance rules
                                                  remain deterministic.

  ROI calculation         Low                     Financial calculations
                                                  require validated
                                                  formulas.

  Budget optimisation     Low                     Mathematical
                                                  optimisation is more
                                                  reliable than LLM
                                                  reasoning.

  Business interpretation High                    Natural-language
                                                  explanations are a
                                                  strong agent use case.

  Scenario comparison     Medium                  Agents orchestrate
                                                  simulations and explain
                                                  results.
  -----------------------------------------------------------------------

**Interview principle:** Agents should handle ambiguity, orchestration
and interpretation. Statistical estimation, financial calculations,
compliance checks and constrained optimisation should remain
deterministic, testable and auditable.

------------------------------------------------------------------------

## 6. MMM modelling methodology

### 6.1 Outcome variables

Use **NBRx (New-to-Brand Prescriptions)** as the primary outcome for the
mature-brand demonstration, while retaining NRx and TRx as additional
outcomes or related analyses.

-   **NBRx:** New-to-brand prescriptions.
-   **NRx:** New prescriptions, using a clearly documented market
    definition.
-   **TRx:** Total prescriptions, including refills.

These measures are not interchangeable. Define the business and
data-source definitions explicitly.

### 6.2 Recommended model

Start with an interpretable regression-based MMM rather than deep
learning.

A simplified formulation:

`NBRx(i,t) = Baseline(i,t) + PromotionalEffect(i,t) + Access(i,t) + Competition(i,t) + Error(i,t)`

Promotional effects can be modelled as:

`PromotionalEffect(i,t) = Σc βc × Hill(Adstock(X(c,i,t)))`

A fuller panel model can include:

-   Territory or segment effects.
-   Time trend and seasonality.
-   Adstocked and saturated channel variables.
-   Market-access variables.
-   Promotion × access interactions.
-   Competitor activity and launch events.
-   Generic-entry effects.
-   Other documented controls.

Use a hierarchical or panel-data approach to account for different
territory and HCP-segment baselines. High-decile and low-decile segments
should not be assumed to have the same prescription potential.

### 6.3 Model comparison

Demonstrate at least three specifications:

  Model                   Purpose
  ----------------------- ---------------------------------------------
  Model 1: Baseline       Trend, seasonality, access and competition
  Model 2: Promotional    Baseline plus promotional drivers
  Model 3: Advanced MMM   Adstock, saturation and access interactions

Evaluate using: - Out-of-time validation. - MAE and RMSE. - R² as a
supporting metric, not the sole selection criterion. - Residual
diagnostics. - Coefficient and response-curve stability. - Business
plausibility. - Parameter recovery against synthetic ground truth.

Example chronological split: - Training: January 2024 -- December
2025. - Validation: January 2026 -- June 2026. - Test: July 2026 --
December 2026.

Do not repeatedly use the test period to select model specifications.

### 6.4 Targeting bias and identification

Reps may call high-prescribing HCPs more frequently. Therefore:

`Correlation(RepCalls, NBRx) > 0`

does not establish that calls caused the increase.

Control for relevant prior performance, HCP decile, territory potential,
historical trends, access and other promotional activities. Consider
lagged variables and sensitivity analysis.

Observational MMM estimates incremental contribution subject to its
assumptions; it does not automatically establish causality. A useful
synthetic extension is to create a controlled holdout or experiment and
compare its known simulated effect with the model estimate.

### 6.5 Model limitations to discuss

-   Correlated promotional channels can make individual effects
    difficult to identify.
-   Short time series limit reliable estimation of carryover and
    saturation.
-   Structural changes can invalidate historical relationships.
-   Model estimates depend on data quality and assumptions.
-   Observational data may contain unmeasured confounding.
-   Uncertainty should be communicated rather than hidden.

------------------------------------------------------------------------

## 7. Channel contribution, ROI and marginal ROI

### 7.1 Channel contribution

A basic removal-based estimate is:

`Contribution(c) = Prediction(AllChannels) - Prediction(WithoutChannel(c))`

For nonlinear models, channel contributions can depend on the order in
which channels are removed. Document the attribution convention. A
Shapley-style decomposition is a possible extension.

### 7.2 ROI

A simple commercial formulation is:

`ROI(c) = (IncrementalValue(c) - Cost(c)) / Cost(c)`

For pharma:

`IncrementalValue(c) = IncrementalTRx(c) × NetContributionPerTRx`

Net contribution per prescription should account for relevant market
economics, rebates, discounts and other applicable costs. List price is
not necessarily realised net price.

Report incremental NBRx as an operational KPI separately from financial
value.

### 7.3 Marginal ROI

`MarginalROI(c) = Change in IncrementalValue(c) / Change in PromotionalSpend(c)`

Marginal ROI is more useful than historical average ROI for allocation
because response curves saturate. A channel with high average ROI may
have lower returns on the next dollar invested.

Illustrative example only:

  Channel                Current spend   Incremental value    ROI
  -------------------- --------------- ------------------- ------
  Field force                     \$4M                \$6M    50%
  HCP digital                     \$2M                \$4M   100%
  Speaker programmes              \$1M              \$1.5M    50%
  DTC                             \$3M              \$3.6M    20%

These figures are illustrative and must not be presented as fitted-model
results.

------------------------------------------------------------------------

## 8. Constrained budget allocation

Use `scipy.optimize` or `cvxpy`. The agent should translate the business
request into an optimisation problem and invoke the solver.

Example request:

> We have an additional \$2 million to invest in the US market next
> quarter. Maximise incremental NBRx while respecting field capacity and
> promotional limits.

### Objective

`Maximise Σc IncrementalNBRx(c, allocation(c))`

### Example constraints

**Budget**

`Σc allocation(c) ≤ 2,000,000`

**Field-force capacity**

`Calls(t) ≤ AvailableRepCapacity(t)`

**Minimum call frequency**

`Calls(h,t) ≥ MinimumFrequency(h,t)`

Apply minimum frequency only to eligible HCPs and where required by the
business policy.

**Samples**

`Samples(t) ≤ SampleCap(t)`

**Speaker programmes**

`SpeakerPrograms(t) ≤ SpeakerCap(t)`

**DTC geography**

`DTC(EU,t) = 0`

Also consider: - Non-negative investment. - Existing contractual
commitments. - Quarterly spending limits. - Minimum and maximum channel
allocations. - Territory-specific rep availability. - HCP targeting
eligibility.

The DTC restriction must be a hard compliance constraint, not a prompt
instruction that an LLM is expected to remember.

### Allocation output

The solver should return: - Recommended allocation by channel, market
and territory where appropriate. - Expected incremental NBRx. - Expected
incremental commercial value. - Marginal ROI by channel. - Constraint
utilisation and binding constraints. - Comparison with current
allocation. - Sensitivity to model uncertainty. - Feasibility status and
any unmet constraints.

Run scenarios such as current allocation, optimised allocation, a 10%
budget reduction, generic entry and an access-restriction scenario.

Do not hardcode the recommended allocation in the demo. Show actual
solver output.

------------------------------------------------------------------------

## 9. Technical architecture and technology stack

Keep the implementation simple and modular.

  -----------------------------------------------------------------------
  Layer                   Recommended tools       Responsibility
  ----------------------- ----------------------- -----------------------
  User interface          Streamlit, Plotly       Dashboard, charts,
                                                  scenario comparison and
                                                  chat

  Agent orchestration     LangGraph, LLM tool     State, routing,
                          calling                 approvals and workflow
                                                  execution

  Analytics               Python, pandas,         Preparation, modelling
                          statsmodels,            and evaluation
                          scikit-learn            

  Optimisation            SciPy or CVXPY          Constrained allocation

  Experiment tracking     MLflow (optional)       Model runs and
                                                  reproducibility

  Storage                 SQLite, Parquet, CSV    Local data and metadata

  Testing                 pytest; validation      Quality, rules and
                          framework as needed     regression tests
  -----------------------------------------------------------------------

A local Streamlit application with LangGraph and Python analytical
services is sufficient. Kubernetes, microservices, cloud deployment and
a vector database are not necessary to prove the concept.

### Suggested repository structure

``` text
agentic-pharma-mmm/
├── app/
│   ├── streamlit_app.py
│   ├── dashboard.py
│   └── chat_interface.py
├── agents/
│   ├── orchestrator.py
│   ├── data_quality_agent.py
│   ├── data_prep_agent.py
│   ├── modelling_agent.py
│   ├── interpretation_agent.py
│   ├── allocation_agent.py
│   └── business_analyst_agent.py
├── data/
│   ├── raw/
│   ├── synthetic/
│   └── processed/
├── src/
│   ├── data_generation/
│   ├── data_quality/
│   ├── feature_engineering/
│   ├── modelling/
│   ├── evaluation/
│   ├── roi/
│   └── optimisation/
├── evaluation/
│   └── ground_truth.json
├── tests/
├── outputs/
├── docs/
│   ├── architecture.md
│   ├── methodology.md
│   └── business_assumptions.md
├── notebooks/
├── requirements.txt
├── config.yaml
├── run.py
└── README.md
```

Keep the ground-truth file outside the pipeline's accessible data paths.
Add a test that verifies production pipeline code does not read it.

------------------------------------------------------------------------

## 10. Demo design

Build a Streamlit application with four main sections.

### 10.1 Data readiness

Show: - Data completeness. - CRM-to-prescription HCP mismatches. -
Calendar convention differences. - Territory realignment. - Prescription
restatements. - EU DTC compliance violation in the synthetic source.

Demonstrate the Data Quality Agent generating a report and requesting
approval for proposed corrections.

### 10.2 Build the MMM model

Example request:

> Build an NBRx response model for Brand A across the US and EU markets.

Show the agent checking readiness, selecting the approved dataset,
initiating model training, comparing model specifications and presenting
diagnostics.

Display: - Actual versus predicted NBRx. - Channel contribution. -
Adstock curves. - Saturation curves. - Validation metrics. - Model
limitations.

### 10.3 Business interpretation

Example question:

> Which promotional channels generate the strongest incremental returns,
> and why?

The response should be grounded in model outputs. It might explain
differences by market, HCP decile or access conditions, but must not
invent numbers or make unsupported causal claims.

### 10.4 Budget allocation and scenario analysis

Example question:

> We have an additional \$2 million to invest next quarter. Recommend
> the optimal channel allocation.

Display the current and optimised allocations, incremental NBRx,
commercial value, marginal ROI and constraint utilisation.

Then ask:

> What if we lose formulary access in 20% of our territories?

The agent should trigger a scenario simulation, rerun the allocation
engine and explain the change.

### Suggested demo questions

1.  What is driving NBRx growth?
2.  Which promotional channels have the highest marginal ROI?
3.  Why is promotional effectiveness different between the US and EU?
4.  What is the optimal allocation of an additional \$2 million?
5.  How would generic entry affect the recommended allocation?
6.  What happens if field-force capacity decreases by 15%?

The key demo journey is:

**Business question → Agent orchestration → Statistical model →
Optimisation → Business recommendation.**

------------------------------------------------------------------------

## 11. Pharma-specific considerations

  -----------------------------------------------------------------------
  Consideration                       What the solution should
                                      demonstrate
  ----------------------------------- -----------------------------------
  HCP segmentation                    Different promotional responses by
                                      specialty and decile

  Market access                       Promotion may be less effective
                                      when formulary access is
                                      restrictive

  Prior authorisation                 Access barriers can affect
                                      prescribing and patient conversion

  Samples                             Sampling may influence HCP
                                      behaviour but is not equivalent to
                                      prescriptions

  Speaker programmes                  Engagement and downstream effects
                                      may have carryover

  DTC restrictions                    US-only DTC in this exercise; zero
                                      DTC in the EU

  Generic entry                       Structural change in the
                                      competitive environment

  Territory changes                   Consistent historical and current
                                      territory mapping

  Rep targeting                       Account for endogeneity and
                                      historical HCP potential

  Regulated prices                    Distinguish list price, net price
                                      and contribution economics
  -----------------------------------------------------------------------

Keep three concepts distinct:

-   **Promotional effectiveness:** estimated incremental prescription
    response associated with activity.
-   **Commercial effectiveness:** incremental economic value created by
    that response.
-   **Operational feasibility:** whether the organisation can execute
    the recommendation.

The allocation engine should consider all three.

------------------------------------------------------------------------

## 12. Submission deliverables

### A. Public GitHub repository or ZIP

The recruiter should be able to clone the repository and run it with one
documented command.

Example setup:

``` bash
git clone <repository-url>
cd agentic-pharma-mmm

python -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt

python run.py
```

The application should generate synthetic data if needed, run
preparation and launch the Streamlit interface. Document any required
environment variables for the LLM provider.

Provide a deterministic demo mode so the application can still be
demonstrated without an API key.

README sections: 1. Business problem. 2. Solution overview. 3.
Architecture. 4. Synthetic data generation. 5. Agent responsibilities.
6. MMM methodology. 7. ROI and optimisation methodology. 8. Installation
and execution. 9. Sample demo questions. 10. Limitations and future
improvements.

### B. Approach document

Create a concise 6--8 page document covering: 1. Business problem and
objectives. 2. Pharma MMx lifecycle. 3. Synthetic data generation
methodology. 4. Data-quality challenges. 5. MMM modelling methodology.
6. Agentic architecture. 7. ROI and allocation methodology. 8.
Governance, limitations and future scope.

### C. Interview presentation

Recommended eight-slide structure:

1.  **Business problem:** Why pharma brand teams need better marketing
    investment decisions.
2.  **End-to-end MMx lifecycle:** Data ingestion through measurement and
    allocation.
3.  **Synthetic data and pharma nuances:** Data grain, promotional
    drivers, access, carryover and planted issues.
4.  **MMM methodology:** Adstock, saturation, interactions, validation
    and interpretation.
5.  **Agentic architecture:** Agents, orchestrator, analytical tools and
    human approvals.
6.  **ROI and optimisation:** Marginal returns, budget allocation and
    constraints.
7.  **Live demonstration:** Complete workflow using the application.
8.  **Governance and roadmap:** Explainability, reproducibility,
    compliance and production considerations.

------------------------------------------------------------------------

## 13. Execution priorities

### Priority 1 --- Must work

-   Realistic synthetic data generator.
-   Data-quality checks and issue detection.
-   Adstock and saturation transformations.
-   Working regression-based MMM.
-   Model evaluation and interpretation.
-   ROI and marginal ROI calculations.
-   Mathematical budget optimiser.
-   Conversational agent that invokes these services.

### Priority 2 --- Strong differentiators

-   LangGraph multi-agent orchestration.
-   Human approval workflow.
-   Access × promotion interactions.
-   Generic-entry scenario simulation.
-   Model uncertainty and sensitivity analysis.
-   Ground-truth recovery evaluation.
-   Audit logs and reproducibility.

### Priority 3 --- Optional

-   Advanced Bayesian MMM.
-   Interactive territory-level maps.
-   Multi-brand modelling.
-   MLflow experiment dashboard.
-   Cloud deployment.

Avoid spending so much time on agent orchestration that the statistical
model and business logic remain superficial.

------------------------------------------------------------------------

## 14. Seven-day execution plan

  Day   Deliverable
  ----- ----------------------------------------------------------------
  1     Business understanding, architecture, synthetic data generator
  2     Data-quality checks, reconciliation and feature engineering
  3     MMM model, adstock, saturation and validation
  4     ROI, marginal ROI and optimisation engine
  5     LangGraph agents and orchestration
  6     Streamlit interface and end-to-end demo
  7     Testing, README, slides and interview rehearsal

Build and test the analytical services independently before integrating
agents.

------------------------------------------------------------------------

## 15. Interview preparation

### MMM and data science

1.  Why did you select NBRx as the primary outcome?
2.  How did you simulate promotional carryover?
3.  Why did you choose a Hill function for saturation?
4.  How do you distinguish promotional impact from baseline prescription
    growth?
5.  How do you address rep targeting bias?
6.  How do you handle multicollinearity between promotional channels?
7.  How do you validate the model?
8.  How would you handle a new brand with insufficient historical data?
9.  How would you model generic entry?
10. How would you quantify uncertainty in ROI?

### Agentic AI

1.  Why use a multi-agent architecture instead of a single agent?
2.  Why LangGraph?
3.  How do agents communicate?
4.  How do you prevent hallucinated financial calculations?
5.  How do you handle agent failures?
6.  Which tasks are deterministic?
7.  How do you evaluate agent performance?
8.  How do you ensure auditability and human oversight?

### Business and optimisation

1.  Why might a high-ROI channel not receive the largest allocation?
2.  How do you calculate marginal ROI?
3.  What happens when a channel reaches saturation?
4.  How do access restrictions influence promotional effectiveness?
5.  How would you optimise allocations across multiple markets?
6.  What happens if the budget is reduced?
7.  How do you account for uncertainty when making investment
    recommendations?

------------------------------------------------------------------------

## 16. Final design principles

Five differentiators should guide implementation:

1.  **Intelligent synthetic data:** known underlying business logic and
    planted issues, with ground truth isolated from the production
    pipeline.
2.  **Genuine statistical MMM:** real model fitting, time-based
    validation and reproducible calculations---not LLM-generated
    predictions.
3.  **Useful agents:** agents investigate data issues, orchestrate model
    iterations, interpret results and translate business requests into
    analytical workflows.
4.  **Mathematically sound allocation:** distinguish an AI-generated
    suggestion from an executable, constraint-aware business decision.
5.  **A coherent business demo:** show the journey from fragmented data
    to a defensible investment decision, rather than six disconnected
    agents.

### Recommended implementation sequence

1.  Finalise Brand A, business assumptions, data schema, promotional
    drivers, prescription-generation logic and planted anomalies.
2.  Build the synthetic data generator.
3.  Implement data quality, reconciliation and feature engineering.
4.  Implement MMM, transformations, validation and evaluation.
5.  Implement ROI, marginal ROI and constrained optimisation.
6.  Build the six agents and LangGraph orchestration.
7.  Build the Streamlit demo, documentation, repository and
    presentation.

**Start with Phase 1: synthetic data design and business assumptions.**
Define the exact columns, data relationships, underlying
prescription-generation logic, promotional effects, market events and
planted anomalies before writing the generator. This foundation
determines whether the eventual MMM model and agentic system are
credible.
