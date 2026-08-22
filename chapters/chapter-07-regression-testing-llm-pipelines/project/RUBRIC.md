# Chapter 7 Project Rubric: Design a Regression Gate for DispatchBrief

Grade your own completed `starter.py` against the five criteria below,
each worth up to 4 points (20 points total). See `README.md` for the
full scenario.

## 1. Per-field threshold design quality (0-4)

- **4:** All 3 fields have the correct `threshold_type`
  (`load_status_match` and `eta_variance_match` both `zero_tolerance`,
  `handoff_note_quality_judge` `tolerance_band`), and each `reasoning`
  names the actual mechanism (no acceptable ambiguity for an exact
  match versus real, expected noise in a judge score) rather than a
  restatement of the label ("this one needs zero tolerance because it's
  deterministic").
- **2:** All 3 threshold types are correct, but one or more reasoning
  fields are generic rather than naming the specific ambiguity-versus-
  noise mechanism.
- **0:** A threshold type is incorrect, or a reasoning field is
  missing/placeholder.

## 2. Regression computation and finding (0-4)

- **4:** `handoff_note_regressed` is correctly `True` (a 0.15 delta
  exceeds the 0.08 tolerance); `regression_finding` correctly identifies
  that both deterministic fields held exactly at baseline while the
  judge field regressed, and states the actual delta versus the actual
  threshold.
- **2:** The regression boolean is correct, but the finding doesn't
  name the specific delta or threshold, or omits that the deterministic
  fields were unaffected.
- **0:** The regression boolean is computed incorrectly, or the finding
  is a placeholder.

## 3. Gate decision accuracy (0-4)

- **4:** `gate_result` is correctly `NEEDS_HUMAN_REVIEW` — the judge
  field regressed, but at low reported confidence, so it correctly
  escalates rather than auto-blocking or auto-passing.
- **2:** A decision is provided but doesn't correctly account for the
  low-confidence judge signal (e.g., `BLOCK` instead of
  `NEEDS_HUMAN_REVIEW`, treating the judge regression the same as a
  deterministic one).
- **0:** `gate_result` is missing or is `PASS` (ignoring a real,
  detected regression entirely).

## 4. Baseline-update decision (0-4)

- **4:** `should_update_baseline` is correctly `False` — the change was
  escalated to a human, and the human rejected it, so the candidate was
  never accepted and the baseline correctly stays put.
- **2:** The value is correct, but for the wrong reason if explained
  elsewhere (e.g., justified as "judge scores never update the
  baseline" rather than "this specific candidate wasn't accepted").
- **0:** `should_update_baseline` is `True`, incorrectly treating an
  escalated-then-rejected change as accepted.

## 5. Incident classification accuracy (0-4)

- **4:** All 4 incidents are correctly classified — incident_1 as
  `correctly_passed` (no regression anywhere), incident_2 as
  `correctly_blocked` (a deterministic regression caught immediately),
  incident_3 as `correctly_escalated` (a low-confidence judge
  regression routed to a human), incident_4 as `floor_only_miss` (a
  fixed absolute floor let a real baseline regression through — this
  chapter's central failure shape).
- **2:** Three of four incidents are correctly classified.
- **0:** Two or more incidents are misclassified.

## Passing bar

**16/20 (80%)** or higher, with no single criterion scoring 0, is a
passing response for this chapter's own self-graded check.

## How this rubric was used to grade `solution.py`

Run `python3 solution.py`. It passes the structural self-check with no
errors (8/8 — all 3 threshold types correct with real reasoning, the
regression boolean and finding both correct, the gate decision correctly
`NEEDS_HUMAN_REVIEW`, the baseline-update decision correctly `False`,
and all 4 incidents correctly classified). On the five judgment
criteria: the threshold reasoning for each field names the actual
ambiguity-versus-noise mechanism rather than restating the label
(criterion 1); the regression finding states the exact delta (0.15)
against the exact threshold (0.08) and confirms the deterministic
fields were unaffected (criterion 2); the gate decision correctly
treats the low-confidence judge regression as an escalation rather than
an automatic block (criterion 3); the baseline-update reasoning
correctly ties the `False` result to the human reviewer's actual
rejection, not a blanket rule about judge fields (criterion 4); and all
4 incidents are classified against the objective facts in their
descriptions, including correctly naming incident_4 as the same
floor-only-miss shape the lesson's own Harrowgate hook demonstrated
(criterion 5) — a full 20/20 reference response.
