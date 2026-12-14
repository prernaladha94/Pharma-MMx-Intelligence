# Business assumptions

## Case-study scope

- Fictional company: Helix Therapeutics.
- Primary demonstration: Brand A, mature primary-care product.
- Markets: US and fictional EU market.
- Period: 36 monthly periods from January 2024 through December 2026.
- 24 territories: 12 per market.
- Specialties: Primary Care, Internal Medicine and Endocrinology.
- Deciles: 1–10.
- Outcomes: NBRx, NRx and TRx.

## Promotional channels

- Field-force calls.
- Samples.
- Speaker programmes.
- HCP digital activity.
- DTC activity (US only under the exercise assumptions).

## Context variables

- Formulary tier and access score.
- Prior authorisation.
- Competitor launch.
- Generic entry from approximately month 19.
- Rep-access restrictions.
- Territory realignment.
- Seasonality and time trend.

## Synthetic-data defects

The generator intentionally introduces:
- CRM/prescription HCP identifier mismatches;
- Friday/Sunday week convention differences;
- territory identifier changes;
- a small number of EU DTC source violations;
- a separate restatement audit extract.

These are planted examples for demonstrating detection and remediation. Their frequencies are synthetic choices, not claims about real-world data quality.

## Definitions to confirm before a production implementation

- Exact NBRx, NRx and TRx definitions by market and source.
- Prescription source and refresh/restatement policy.
- HCP identity resolution and territory history.
- Channel activity and spend units.
- Net price, rebates, discounts and contribution margin.
- Market-specific promotional and DTC rules.
- Rep capacity and minimum-call policies.
- Sample and speaker-programme caps.
- Whether optimisation objective is NBRx, TRx, contribution, or a multi-objective combination.
