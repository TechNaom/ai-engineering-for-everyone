# Chapter 12 Project: Design Thistlecombe Regional Health Network's Observability Instrumentation Plan for IntakeNote

This project applies this chapter's observability method end to end, on
one concrete system you haven't seen before: real instrumentation-level
design across three genuinely different components, a real log-
completeness check, a real trace-ordering check, a real predictive-alert
computation with a written finding, and incident classification.

## The scenario

Thistlecombe Regional Health Network is a fictional regional healthcare
system. Its tool "IntakeNote" has three components with genuinely
different observability needs: a three-step, patient-facing symptom-
intake pipeline (extract symptoms, assess urgency, draft a nurse-facing
summary) where a nurse acts on the final output in real time; a single,
standalone appointment-reminder text generator with no downstream steps
at all; and a fully offline nightly batch job that summarizes closed
intake notes for a monthly compliance report, with a human review step
already in place before it ships.

## The task

Using `starter.py`, produce:

1. **Instrumentation-design plan** — choose an instrumentation level
   (`full_logging_tracing_alerting`, `logging_only`, or
   `logging_with_batch_review`) for each of IntakeNote's three
   components, with real reasoning naming what makes each component the
   kind of component it is.
2. **Log completeness check** — use the chapter's
   `log_entry_completeness_check()` against a real IntakeNote log entry
   fixture, and write a finding explaining what an incident investigator
   could not determine from it as it stands.
3. **Trace-ordering check** — use `validate_trace_span_ordering()`
   against a real 3-step `symptom_extraction_pipeline` trace fixture to
   find its real, planted overlap bug.
4. **Predictive-alert check** — use `predictive_alert_decision()` against
   IntakeNote's real recent negative-flag-rate window, and write a
   finding explaining why the result is a predictive, not reactive, catch.
5. **Incident classification** — classify four of IntakeNote's real
   incidents as one a structured log would have caught, one a trace
   would have localized, one a predictive monitor would have caught
   early, or one that had already been delivered and acted on before any
   fix could matter.

## Why this project, not something more open-ended

This is the Chapter 12-specific version of the same shape Chapters
5-11's projects used: not "build a full observability platform" (that's
the kind of system a real platform team assembles with real tooling),
but "apply this chapter's instrumentation-level design, log-completeness,
trace-ordering, and predictive-alert disciplines, correctly, to a system
the lesson never showed you the answer for" — including the harder
judgment call of recognizing when full tracing or real-time alerting's
core value genuinely doesn't apply, because a specific component has no
multi-step path to trace or no live exposure for a predictive catch to
protect.

## How to run it

```bash
python3 starter.py
```

Part 1's reasoning fields and Parts 2 and 4's finding fields are
open-ended (there's more than one defensible way to phrase them), so the
script runs a **structural self-check**: are all 3 instrumentation levels
present with real reasoning, are they the objectively correct level for
each component, is the log-completeness result correctly computed, is the
finding a real note and not a placeholder, is the trace-ordering result
correctly computed, is the alert decision correctly computed, and are all
4 incidents correctly classified. It does not grade whether your
reasoning prose matches the reference solution's exact wording.

## How to check your work for real

1. Run the structural self-check above until it passes.
2. Compare your full response against `solution.py` — not to match its
   exact wording, but to check whether your instrumentation-level
   reasoning names the actual mechanism (multi-step-pipeline-plus-real-
   time-exposure versus single-step-with-no-trace-path versus offline-
   batch-with-existing-human-review), and whether your findings connect
   each computed result back to a real, specific consequence.
3. Self-grade against `RUBRIC.md`.

## Files

- `starter.py` — the scenario, your response template, and the structural
  self-check.
- `solution.py` — one complete, valid reference response.
- `RUBRIC.md` — the grading criteria.
- `index.html` — the styled project page (same content as this file, for
  browser reading).
