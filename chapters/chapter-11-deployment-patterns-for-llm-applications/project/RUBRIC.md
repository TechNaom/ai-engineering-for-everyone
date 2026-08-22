# Chapter 11 Project Rubric: Design Vellcross Pharmacy Network's Deployment Plan for RefillNote

Grade your own completed `starter.py` against the five criteria below,
each worth up to 4 points (20 points total). See `README.md` for the full
scenario.

## 1. Deployment-stage design plan quality (0-4)

- **4:** All 3 components have the correct `stage_type`
  (`patient_chat_widget` &rarr; `shadow_then_canary`;
  `pharmacist_flag_summary` &rarr; `canary_only`;
  `disclaimer_footer_typo_fix` &rarr; `full_rollout_direct`), and each
  `reasoning` names the actual mechanism (never-tested behavior reaching
  a patient directly with no review step, an already-proven pattern with
  a human-review safety net reducing but not eliminating the need for
  staging, or genuinely zero behavior change making any staging
  pointless) rather than a restatement of the label ("this one needs
  shadow because it's high-risk").
- **2:** All 3 stage types are correct, but one or more reasoning fields
  are generic rather than naming the specific mechanism.
- **0:** A stage type is incorrect, or a reasoning field is
  missing/placeholder.

## 2. Canary computation and finding (0-4)

- **4:** `patient_chat_widget_canary_outcome` is correctly computed
  (`"rollback"`); `canary_finding` correctly names both real signals that
  drove it — the 2.5% error rate (10/400) exceeding the 2% ceiling (2x
  the 1% baseline) AND the 680ms p95 latency exceeding the 650ms ceiling
  (1.3x the 500ms baseline) — not just one of the two.
- **2:** The outcome is computed correctly, but the finding names only
  one of the two real signals that triggered it.
- **0:** The outcome is computed incorrectly, or the finding is a
  placeholder.

## 3. Rollback-restorability accuracy (0-4)

- **4:** `patient_chat_widget_rollback_restorability` is correctly
  `"not_cleanly_restorable"` — structural routing state bundled into the
  same config surface as a simple value, with no versioned history to
  revert to, is exactly the RecapCast-shaped gap this chapter's rollback
  section warns against, correctly identified here in a fresh fixture.
- **2:** A value is provided but doesn't correctly apply the rule (for
  example, calling it cleanly restorable because "it's just a config
  file," missing that bundled structural state without version history
  is the actual disqualifying condition).
- **0:** `patient_chat_widget_rollback_restorability` is missing or
  clearly wrong.

## 4. Staging-investment judgment (0-4)

- **4:** `should_stage_typo_fix_like_chat_widget` is correctly `False`,
  and `typo_fix_staging_reasoning` correctly explains that shadowing and
  canarying exist to observe a real behavior change before full exposure,
  and a reviewed, non-behavioral text correction has no new behavior for
  either stage to observe — not a generic "staging takes too much time"
  objection.
- **2:** The `False` value is correct, but the reasoning doesn't connect
  it to the component's actual zero-new-behavior nature.
- **0:** `should_stage_typo_fix_like_chat_widget` is `True`, missing the
  central honest point of this chapter's staging discipline: shadow and
  canary stages exist to answer real questions about real behavior
  change, and forcing every change through them regardless of whether
  there's any behavior to observe is its own kind of waste.

## 5. Incident classification accuracy (0-4)

- **4:** All 4 incidents are correctly classified — incident_1 as
  `shadow_correctly_caught_a_break` (a real formatting mismatch surfaced
  with zero patient exposure), incident_2 as
  `canary_correctly_limited_exposure` (a bad version reaching only a 5%
  slice instead of every patient), incident_3 as
  `rollback_gap_from_bundled_config` (a safety-relevant escalation rule
  silently reverting alongside an unrelated wording tweak — this
  chapter's central failure shape, from the lesson's own RecapCast hook),
  and incident_4 as `output_already_delivered_uncorrectable` (a patient
  already read and acted on incorrect output before any fix shipped).
- **2:** Three of four incidents are correctly classified.
- **0:** Two or more incidents are misclassified.

## Passing bar

**16/20 (80%)** or higher, with no single criterion scoring 0, is a
passing response for this chapter's own self-graded check.

## How this rubric was used to grade `solution.py`

Run `python3 solution.py`. It passes the structural self-check with no
errors (9/9 — all 3 stage types correct with real reasoning, the canary
outcome correctly `"rollback"`, the rollback-restorability check
correctly `"not_cleanly_restorable"`, the staging-investment judgment
correctly `False`, and all 4 incidents correctly classified). On the
five judgment criteria: the stage-selection reasoning for each component
names the actual never-tested-plus-direct-exposure, proven-pattern-plus-
human-review, or zero-new-behavior mechanism rather than restating the
label (criterion 1); the canary finding names both the error-rate and
latency signals that independently justified rollback (criterion 2); the
rollback-restorability reasoning correctly identifies bundled structural
state with no versioned history as the disqualifying condition
(criterion 3); the staging-investment reasoning correctly ties `False` to
the typo fix's genuine absence of any new behavior rather than a generic
efficiency complaint (criterion 4); and all 4 incidents are classified
against the objective facts in their descriptions, including correctly
naming incident_3 as the same bundled-config rollback-gap shape the
lesson's own RecapCast hook demonstrated (criterion 5) — a full 20/20
reference response.
