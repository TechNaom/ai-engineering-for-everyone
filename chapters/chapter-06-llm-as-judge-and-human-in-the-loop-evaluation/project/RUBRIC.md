# Chapter 6 Project Rubric: Calibrate a Judge and Design Human-in-the-Loop Review for SupportScribe

Grade your own completed `starter.py` against the five criteria below,
each worth up to 4 points (20 points total). See `README.md` for the
full scenario.

## 1. Judge rubric design quality (0-4)

- **4:** All 5 levels have a real, concrete description naming what that
  level actually looks like (e.g., "names the specific decision and
  reason, states the refund amount, gives a next step" versus "reads as
  a bare status-code translation with no real explanation") — not a
  restatement of the number ("this is a 5, it's good").
- **2:** All 5 levels are present and structurally valid, but one or
  more descriptions are generic ("this one is well written") rather
  than naming a concrete, checkable difference between adjacent levels.
- **0:** A level is missing, or descriptions are placeholder text/too
  short to convey a real standard.

## 2. Judge-model choice and reasoning (0-4)

- **4:** `judge_model_choice` is `model_b` (the model from a different
  provider), with reasoning that correctly names self-preference bias
  as the mechanism `model_a` and `model_c` both risk (sharing the
  generator's model family), not just "model_b seems safer."
- **2:** The correct model is chosen, but the reasoning is generic
  ("it's a different model, so it's more fair") rather than naming
  self-preference bias specifically.
- **0:** `model_a` or `model_c` is chosen, or the reasoning field is
  missing/placeholder.

## 3. Judge calibration and trust-bar decision (0-4)

- **4:** `calibration_agreement_rate` is correctly computed as
  0.8333... (10 of 12 cases agree within one rubric point);
  `judge_ready_for_production` is correctly `False` (below the 0.85
  trust bar); `calibration_finding` correctly explains that the judge
  isn't yet ready for unsupervised scoring and connects this to needing
  a larger human-review share until recalibrated.
- **2:** The arithmetic and readiness decision are both correct, but
  `calibration_finding` doesn't connect the result to its consequence
  for human-review volume.
- **0:** The agreement rate or readiness decision is computed
  incorrectly, or `calibration_finding` is a placeholder.

## 4. Bias identification accuracy (0-4)

- **4:** All 4 incidents are correctly classified — incident_1 as
  `self_preference` (same model family, systematically favors its own
  outputs), incident_2 as `position` (order-dependent pairwise
  verdicts), incident_3 as `verbosity` (boilerplate length scoring
  higher), incident_4 as `drift` (agreement declining over time with no
  judge changes).
- **2:** Three of four incidents are correctly classified.
- **0:** Two or more incidents are misclassified.

## 5. Human-in-the-loop sampling and escalation design (0-4)

- **4:** `total_human_reviewed_per_week` is correctly computed as 242
  (120 priority cases + 122 baseline cases from 2.5% of the remaining
  4,880); all 5 escalation attributes are correctly classified —
  `judge_confidence_low`, `refund_amount_over_500`, and
  `customer_disputed_previously` as `True`; `decision_code_is_approved`
  and `explanation_passes_length_check` as `False` (a routine passing
  deterministic check or a favorable outcome is not, on its own, a
  reason to escalate).
- **2:** The sampling arithmetic is correct but one escalation attribute
  is misclassified, or vice versa.
- **0:** The sampling arithmetic is wrong, or two or more escalation
  attributes are misclassified.

## Passing bar

**16/20 (80%)** or higher, with no single criterion scoring 0, is a
passing response for this chapter's own self-graded check.

## How this rubric was used to grade `solution.py`

Run `python3 solution.py`. It passes the structural self-check with no
errors (10/10 — all 5 rubric levels present, judge model correctly
`model_b` with real reasoning, calibration arithmetic and
production-readiness decision both correct, all 4 bias incidents
correctly identified, weekly human-review total correctly computed, all
5 escalation triggers correctly classified). On the five judgment
criteria: the rubric levels each name a concrete, checkable difference
between adjacent scores (criterion 1); the judge-model reasoning names
self-preference bias directly as the mechanism `model_a` and `model_c`
both risk (criterion 2); the calibration finding correctly states the
83.3% rate falls short of the 85% trust bar and connects this to needing
a larger human-review share until recalibration (criterion 3); all 4
bias incidents are classified correctly against the objective facts in
their descriptions (criterion 4); and the sampling arithmetic (242 total
weekly reviews) and all 5 escalation classifications are correct,
correctly separating true escalation triggers from routine
passing-checks and favorable outcomes (criterion 5) — a full 20/20
reference response.
