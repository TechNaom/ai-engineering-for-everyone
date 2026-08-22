# Chapter 10 Project Rubric: Design Corrigan Steelworks' Reliability Controls for LineWatch

Grade your own completed `starter.py` against the five criteria below,
each worth up to 4 points (20 points total). See `README.md` for the full
scenario.

## 1. Reliability-design plan quality (0-4)

- **4:** All 3 components have the correct `treatment_type`
  (`realtime_anomaly_alert` &rarr; `circuit_breaker_and_fallback`;
  `daily_shift_summary_report` &rarr; `retry_with_backoff`;
  `malformed_sensor_payload_ingestion` &rarr; `fail_fast_no_retry`), and
  each `reasoning` names the actual mechanism (concurrency-plus-stakes
  driving the need for shared circuit-breaker awareness, single-caller-
  plus-deadline-tolerance making a circuit breaker unnecessary, or a
  deterministic failure making retries pure waste) rather than a
  restatement of the label ("this one needs a circuit breaker because
  it's high-stakes").
- **2:** All 3 treatment types are correct, but one or more reasoning
  fields are generic rather than naming the specific mechanism.
- **0:** A treatment type is incorrect, or a reasoning field is
  missing/placeholder.

## 2. Reliability computation and finding (0-4)

- **4:** `anomaly_alert_3rd_retry_delay` and
  `anomaly_alert_circuit_should_trip` are both correctly computed (0.8
  and `True` respectively); `reliability_finding` correctly explains why
  the anomaly-alert component needs backoff (real recovery room for one
  station's own retries) AND a circuit breaker (stopping ~25 stations
  from independently compounding load onto an already-unhealthy
  provider) together, not either alone.
- **2:** Both values are computed correctly, but the finding doesn't
  explain why both mechanisms are needed together for this specific
  component.
- **0:** Either value is computed incorrectly, or the finding is a
  placeholder.

## 3. Fallback-decision accuracy (0-4)

- **4:** `anomaly_alert_fallback_decision` is correctly
  `"clear_failure"` — real-time accuracy is required for a safety alert,
  which this chapter's own fallback rule treats as overriding a
  secondary model or a cache, correctly applied here even though a
  cached response technically exists.
- **2:** A decision is provided but doesn't correctly apply the rule
  (for example, chooses the stale cache despite the real-time-accuracy
  requirement).
- **0:** `anomaly_alert_fallback_decision` is missing or clearly wrong.

## 4. Circuit-breaker-investment judgment (0-4)

- **4:** `should_add_circuit_breaker_to_shift_summary` is correctly
  `False`, and `shift_summary_circuit_breaker_reasoning` correctly
  explains that a circuit breaker's core value — shared awareness across
  many independent, concurrent callers — doesn't apply to a job with
  exactly one caller, and that the job's own deadline tolerance already
  covers what a breaker would otherwise add.
- **2:** The `False` value is correct, but the reasoning doesn't connect
  it to the component's actual single-caller structure (for example, a
  generic "circuit breakers add complexity" statement instead of naming
  the real mechanism mismatch).
- **0:** `should_add_circuit_breaker_to_shift_summary` is `True`, missing
  the central honest point of this chapter's circuit-breaker section: the
  pattern solves a specific, real problem (many callers piling onto one
  unhealthy dependency) that doesn't exist for a single-caller job.

## 5. Incident classification accuracy (0-4)

- **4:** All 4 incidents are correctly classified — incident_1 as
  `retry_correctly_applied` (backoff-protected retries succeeding without
  adding meaningful extra load), incident_2 as
  `circuit_breaker_correctly_applied` (a shared breaker correctly
  stopping all 25 stations from independently retrying into a real
  degradation), incident_3 as `retry_storm_from_missing_backoff`
  (immediate, uncoordinated retries turning a minor slowdown into a
  longer outage — this chapter's central failure shape, from the
  lesson's own BindLine hook), and incident_4 as
  `fallback_silently_presented_as_primary` (a fallback response used
  without disclosing that it was a fallback at all).
- **2:** Three of four incidents are correctly classified.
- **0:** Two or more incidents are misclassified.

## Passing bar

**16/20 (80%)** or higher, with no single criterion scoring 0, is a
passing response for this chapter's own self-graded check.

## How this rubric was used to grade `solution.py`

Run `python3 solution.py`. It passes the structural self-check with no
errors (10/10 — all 3 treatment types correct with real reasoning, both
reliability numbers correct, the fallback decision correctly
`"clear_failure"`, the circuit-breaker-investment judgment correctly
`False`, and all 4 incidents correctly classified). On the five judgment
criteria: the treatment-plan reasoning for each component names the
actual concurrency-and-stakes, single-caller-and-deadline-tolerance, or
determinism mechanism rather than restating the label (criterion 1); the
reliability finding explains why the anomaly-alert component needs
backoff and a circuit breaker together, not either alone (criterion 2);
the fallback decision correctly applies the real-time-accuracy-overrides-
everything rule even with a technically-available cache (criterion 3);
the circuit-breaker-investment reasoning correctly ties `False` to the
shift-summary report's single-caller structure rather than a generic
complexity objection (criterion 4); and all 4 incidents are classified
against the objective facts in their descriptions, including correctly
naming incident_3 as the same retry-storm-from-missing-backoff shape the
lesson's own BindLine hook demonstrated (criterion 5) — a full 20/20
reference response.
