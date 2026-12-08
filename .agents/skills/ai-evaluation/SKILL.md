---
name: ai-evaluation
description: Plan or review reproducible LIBOTIX agent evaluations and baseline comparisons.
---

# ai-evaluation

1. Read R1-06 and relevant plan/evaluation specifications; identify authorized datasets and evaluator separation. Never access or expose evaluator-private labels or held-out scenarios to implementation or runtime agents.
2. Specify independent executable fixtures, deterministic scoring, matched resource budgets, baseline comparisons, ablations, adversarial and invalid-output cases, drift and resource measurements. Preserve required repetitions, metrics and blind split.
3. Report dataset provenance, counts, seeds, coverage, costs, uncertainty and actual results. Do not treat authoring records or mocks as live evaluation; stop release claims when evidence or privacy boundaries are missing.
