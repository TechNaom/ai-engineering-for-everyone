# Chapter 12 Project Rubric: Design Thistlecombe Regional Health Network's Observability Instrumentation Plan for IntakeNote

Grade your own completed `starter.py` against the five criteria below,
each worth up to 4 points (20 points total). See `README.md` for the full
scenario.

## 1. Instrumentation-level design plan quality (0-4)

- **4:** All 3 components have the correct `instrumentation_level`
  (`symptom_extraction_pipeline` &rarr; `full_logging_tracing_alerting`;
  `appointment_reminder_text` &rarr; `logging_only`;
  `archived_intake_notes_summary` &rarr; `logging_with_batch_review`), and
  each `reasoning` names the actual mechanism (a genuinely sequential,
  real-time patient-facing pipeline needing tracing to localize a
  problem plus predictive alerting to catch a developing one; a
  single-step call with no downstream path for tracing to add value; or
  an offline batch job with no live exposure and an existing human
  review step) rather than a restatement of the label ("this one needs
  full instrumentation because it's important").
- **2:** All 3 levels are correct, but one or more reasoning fields are
  generic rather than naming the specific mechanism.
- **0:** A level is incorrect, or a reasoning field is missing/placeholder.

## 2. Log-completeness check and finding (0-4)

- **4:** `intakenote_log_missing_fields` is correctly computed
  (`["cost_usd", "output_excerpt"]`); `log_completeness_finding`
  correctly names what an investigator could NOT determine from the
  entry as it stands (what the call actually cost, and what it actually
  returned) — not just restating which fields are missing.
- **2:** The missing-fields list is computed correctly, but the finding
  doesn't connect the gap to a real investigative consequence.
- **0:** The missing-fields list is computed incorrectly, or the finding
  is a placeholder.

## 3. Trace-ordering check accuracy (0-4)

- **4:** `intakenote_trace_violations` is correctly computed
  (identifying the real overlap between `assess_urgency` and
  `draft_summary`) — a planted, findable bug in a fresh fixture, correctly
  caught here.
- **2:** A value is provided but doesn't correctly apply the ordering
  rules (for example, missing the overlap or flagging a span that is
  actually correctly ordered).
- **0:** `intakenote_trace_violations` is missing or clearly wrong.

## 4. Predictive-alert check and finding (0-4)

- **4:** `intakenote_alert_decision` is correctly `"watch"`, and
  `alert_finding` correctly names both the real current value (3.4%,
  still under the 5% hard ceiling) AND the real rising trend that
  triggers the predictive catch (slope 0.0065, over the 0.004 threshold)
  — not just one of the two.
- **2:** The decision is computed correctly, but the finding names only
  one of the two real signals that justify it, or conflates it with a
  reactive threshold explanation.
- **0:** The decision is computed incorrectly, or the finding is a
  placeholder.

## 5. Incident classification accuracy (0-4)

- **4:** All 4 incidents are correctly classified — incident_1 as
  `structured_logging_would_have_caught_it` (no way to tell which prompt
  version drafted a flagged output), incident_2 as
  `tracing_would_have_localized_it` (a slow pipeline step hidden inside
  an aggregate latency number for weeks), incident_3 as
  `predictive_monitor_would_have_caught_it_early` (a 30-hour rising trend
  invisible to any fixed-threshold-only monitor — this chapter's central
  failure shape, from the lesson's own TicketFlow hook), and incident_4
  as `already_delivered_uncorrectable` (a nurse already acted on an
  incorrect drafted note before any fix shipped).
- **2:** Three of four incidents are correctly classified.
- **0:** Two or more incidents are misclassified.

## Passing bar

**16/20 (80%)** or higher, with no single criterion scoring 0, is a
passing response for this chapter's own self-graded check.

## How this rubric was used to grade `solution.py`

Run `python3 solution.py`. It passes the structural self-check with no
errors (9/9 — all 3 instrumentation levels correct with real reasoning,
the log-completeness result correctly `["cost_usd", "output_excerpt"]`,
the trace-ordering result correctly identifying the
`assess_urgency`/`draft_summary` overlap, the alert decision correctly
`"watch"`, and all 4 incidents correctly classified). On the five
judgment criteria: the instrumentation-level reasoning for each component
names the actual pipeline-plus-real-time-exposure, no-trace-path, or
offline-batch-with-review mechanism rather than restating the label
(criterion 1); the log-completeness finding names the real, specific
investigative gap (cost and actual output both unknown) rather than just
repeating the missing-field names (criterion 2); the trace-ordering
result correctly identifies the planted overlap (criterion 3); the
alert finding names both the real current value and the real rising
slope that justify a predictive "watch," not a reactive threshold catch
(criterion 4); and all 4 incidents are classified against the objective
facts in their descriptions, including correctly naming incident_3 as
the same rising-trend-invisible-to-a-flat-monitor shape the lesson's own
TicketFlow hook demonstrated (criterion 5) — a full 20/20 reference
response.

## Why this rubric, and not a broader "build a full observability stack" bar

A rubric that required an actual running logging/tracing/alerting
pipeline (a real database, a real dashboard, a real alerting integration)
would be testing infrastructure-engineering skill this course doesn't
teach, not the observability-instrumentation *design* judgment this
chapter is actually about. The five criteria above deliberately mirror
Chapter 11's own project rubric shape (a design plan graded for real
mechanism-naming, not label-matching; computed results checked against
one objectively correct answer; incident classification checked against
objective facts) because Chapter 12's assessment shape is the direct,
non-novel continuation of that same pattern — not a harder or
differently-shaped bar. 16/20 (no criterion at 0) is set at the same
level as every project since Chapter 5's for the same reason: passing
requires getting every objectively-checkable fact right and showing real
reasoning on at least most of the judgment calls, not reciting the
lesson's own hook back verbatim.
