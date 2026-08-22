"""
Chapter 12 Project: Design Thistlecombe Regional Health Network's
Observability Instrumentation Plan for IntakeNote

See README.md for the full scenario. Fill in every TODO below, then run:

    python3 starter.py

to see a structural self-check. This checks completeness and the facts
about IntakeNote's fixture data and incident history that have one
objectively correct answer (the same way Chapter 11's project checked its
deployment arithmetic and incident classifications) -- it does not grade
the open-ended reasoning prose in Part 1. Compare your full response
against solution.py, then self-grade against RUBRIC.md.
"""

# ---------------------------------------------------------------------------
# Part 1 -- Instrumentation-design plan. IntakeNote has three components.
# For each, choose an instrumentation_level ("full_logging_tracing_alerting",
# "logging_only", or "logging_with_batch_review") and give a real reason
# (20+ characters) naming what makes that component the kind of component
# it is.
# ---------------------------------------------------------------------------
INTAKENOTE_COMPONENTS = {
    "symptom_extraction_pipeline": "A three-step, patient-facing intake pipeline (extract symptoms, assess urgency, draft a nurse-facing summary) where each step's output feeds the next, and a nurse acts on the final drafted summary in real time.",
    "appointment_reminder_text": "A single, standalone LLM call that drafts one SMS reminder text per appointment -- no downstream steps, no other LLM call depends on its output, and no other step's output feeds into it.",
    "archived_intake_notes_summary": "A nightly, fully offline batch job that summarizes the day's already-closed intake notes for a monthly compliance report -- no live patient or nurse ever sees its output in real time, and any error is caught in the next business day's manual review before the report ships.",
}

# TODO 1: fill in instrumentation_level and reasoning for each component.
instrumentation_design_plan = {
    "symptom_extraction_pipeline": {
        "instrumentation_level": "full_logging_tracing_alerting",
        "reasoning": "A genuinely sequential, patient-facing three-step pipeline where a nurse acts on the final drafted summary in real time -- structured logs alone couldn't localize which step degraded, so it needs real per-step tracing to find where a problem happens, plus a trend-based monitor to catch a developing degradation (like a technically-valid-but-worse summary) before it accumulates into a real patient-safety incident.",
    },
    "appointment_reminder_text": {
        "instrumentation_level": "logging_only",
        "reasoning": "A single, standalone call with no downstream steps and nothing else depending on its output -- there is no multi-step path for a trace to localize a problem within, so full distributed tracing adds no real value here, but structured logging is still required to know what any individual reminder actually said and cost.",
    },
    "archived_intake_notes_summary": {
        "instrumentation_level": "logging_with_batch_review",
        "reasoning": "A fully offline, nightly batch job with no live patient or nurse ever exposed to its output in real time, and a manual review step already catches any error before the report ships -- real-time predictive alerting's core value (catching a developing incident before it reaches a user) doesn't apply to a job nothing live depends on, but structured logs still matter for after-the-fact compliance review.",
    },
}

# ---------------------------------------------------------------------------
# Part 2 -- Log completeness check. Use log_entry_completeness_check()
# (already implemented) against IntakeNote's real log entry fixture below,
# which is missing cost_usd and has an empty output_excerpt.
# ---------------------------------------------------------------------------
REQUIRED_LOG_FIELDS = {"request_id", "timestamp", "prompt_version", "model_version",
                        "latency_ms", "cost_usd", "status", "output_excerpt"}

def log_entry_completeness_check(entry):
    return sorted(f for f in REQUIRED_LOG_FIELDS if entry.get(f) in (None, ""))


INTAKENOTE_LOG_ENTRY = {
    "request_id": "in-3301", "timestamp": 1787401000.0,
    "prompt_version": "v9", "model_version": "gpt-x-2026-06",
    "latency_ms": 1120, "cost_usd": None, "status": "ok",
    "output_excerpt": "",
}

# TODO 2a: call log_entry_completeness_check() on INTAKENOTE_LOG_ENTRY and
# assign the result.
intakenote_log_missing_fields = log_entry_completeness_check(INTAKENOTE_LOG_ENTRY)

# TODO 2b: a real, descriptive finding (20+ characters) explaining what an
# incident investigator would NOT be able to determine from this log entry
# as it stands.
log_completeness_finding = (
    "With cost_usd missing and output_excerpt empty, an investigator can see "
    "this call ran in 1120ms and returned status ok, but cannot see what it "
    "actually cost or what it actually said -- exactly the gap that would "
    "block confirming whether a specific flagged request produced a real, "
    "readable summary or a degraded one."
)

# ---------------------------------------------------------------------------
# Part 3 -- Trace-ordering check. Use validate_trace_span_ordering()
# (already implemented) against IntakeNote's real 3-step
# symptom_extraction_pipeline trace fixture below.
# ---------------------------------------------------------------------------
def validate_trace_span_ordering(trace):
    violations = []
    by_id = {s["span_id"]: s for s in trace}
    for s in trace:
        parent = by_id.get(s["parent_span_id"]) if s["parent_span_id"] else None
        if parent:
            if s["start_ts"] < parent["start_ts"]:
                violations.append(f"{s['step_name']} starts before its parent span")
            if s["end_ts"] > parent["end_ts"]:
                violations.append(f"{s['step_name']} ends after its parent span")
    children_by_parent = {}
    for s in trace:
        if s["parent_span_id"]:
            children_by_parent.setdefault(s["parent_span_id"], []).append(s)
    for _, children in children_by_parent.items():
        ordered = sorted(children, key=lambda s: s["start_ts"])
        for a, b in zip(ordered, ordered[1:]):
            if b["start_ts"] < a["end_ts"]:
                violations.append(f"{a['step_name']} and {b['step_name']} overlap")
    return violations


INTAKENOTE_TRACE = [
    {"span_id": "root", "step_name": "handle_intake", "start_ts": 0.0, "end_ts": 5.0, "parent_span_id": None},
    {"span_id": "s1", "step_name": "extract_symptoms", "start_ts": 0.0, "end_ts": 1.6, "parent_span_id": "root"},
    {"span_id": "s2", "step_name": "assess_urgency", "start_ts": 1.6, "end_ts": 3.2, "parent_span_id": "root"},
    {"span_id": "s3", "step_name": "draft_summary", "start_ts": 3.0, "end_ts": 5.0, "parent_span_id": "root"},
]

# TODO 3: call validate_trace_span_ordering() on INTAKENOTE_TRACE and
# assign the result.
intakenote_trace_violations = validate_trace_span_ordering(INTAKENOTE_TRACE)

# ---------------------------------------------------------------------------
# Part 4 -- Predictive-alert check. Use predictive_alert_decision() (already
# implemented) against IntakeNote's real recent negative-flag-rate window:
# [0.008, 0.013, 0.019, 0.026, 0.034] (five consecutive daily readings,
# still under the 5% hard ceiling but clearly climbing).
# ---------------------------------------------------------------------------
def trend_slope(values):
    n = len(values)
    if n < 2:
        return 0.0
    xs = list(range(n))
    mean_x, mean_y = sum(xs) / n, sum(values) / n
    num = sum((xs[i] - mean_x) * (values[i] - mean_y) for i in range(n))
    den = sum((xs[i] - mean_x) ** 2 for i in range(n))
    return num / den if den else 0.0

def predictive_alert_decision(error_rate_window, hard_ceiling=0.05, rising_slope_threshold=0.004):
    current = error_rate_window[-1]
    if current >= hard_ceiling:
        return "alert"
    if trend_slope(error_rate_window) >= rising_slope_threshold:
        return "watch"
    return "ok"


INTAKENOTE_FLAG_RATE_WINDOW = [0.008, 0.013, 0.019, 0.026, 0.034]

# TODO 4a: call predictive_alert_decision() on INTAKENOTE_FLAG_RATE_WINDOW
# and assign the result.
intakenote_alert_decision = predictive_alert_decision(INTAKENOTE_FLAG_RATE_WINDOW)

# TODO 4b: a real, descriptive finding (20+ characters) explaining WHY this
# decision is a predictive, not reactive, catch -- name the actual current
# value and the hard ceiling, not just the final word.
alert_finding = (
    "The most recent reading (3.4%) is still comfortably under the 5% hard "
    "ceiling, so a simple threshold rule would stay silent here -- but the "
    "window's own trend is rising fast enough (slope 0.0065, over the 0.004 "
    "rising-slope threshold) that it will likely cross 5% soon if unchanged, "
    "which is exactly the predictive case a threshold-only rule can't catch."
)

# ---------------------------------------------------------------------------
# Part 5 -- Incident classification. Classify each of IntakeNote's real
# historical incidents below as one of: "structured_logging_would_have_caught_it",
# "tracing_would_have_localized_it", "predictive_monitor_would_have_caught_it_early",
# or "already_delivered_uncorrectable".
# ---------------------------------------------------------------------------
INCIDENTS = {
    "incident_1": "A structured-log gap meant nobody could tell which prompt version had drafted a specific flagged nurse summary -- engineers had to manually compare the output word-for-word against known prompt templates to even guess which version ran.",
    "incident_2": "The symptom_extraction_pipeline's total latency was measured at roughly 9 seconds end-to-end for weeks before anyone realized draft_summary alone, not symptom extraction or urgency assessment, accounted for about 80% of that time.",
    "incident_3": "IntakeNote's negative-flag rate on drafted nurse summaries had been climbing steadily for 30 hours before it crossed any fixed alert threshold, and no trend-based monitor existed to catch the climb while it was still small.",
    "incident_4": "A drafted nurse summary containing an incorrect medication-dosage note was already read and acted on by a nurse before the underlying data error that caused it was caught and fixed.",
}

# TODO 5: classify each incident above.
incident_classifications = {
    "incident_1": "structured_logging_would_have_caught_it",
    "incident_2": "tracing_would_have_localized_it",
    "incident_3": "predictive_monitor_would_have_caught_it_early",
    "incident_4": "already_delivered_uncorrectable",
}


# ===========================================================================
# Structural self-check -- do not need to edit anything below this line.
# ===========================================================================

VALID_INSTRUMENTATION_LEVELS = {"full_logging_tracing_alerting", "logging_only", "logging_with_batch_review"}
CORRECT_INSTRUMENTATION_LEVELS = {
    "symptom_extraction_pipeline": "full_logging_tracing_alerting",
    "appointment_reminder_text": "logging_only",
    "archived_intake_notes_summary": "logging_with_batch_review",
}

VALID_INCIDENT_TYPES = {
    "structured_logging_would_have_caught_it", "tracing_would_have_localized_it",
    "predictive_monitor_would_have_caught_it_early", "already_delivered_uncorrectable",
}
CORRECT_INCIDENT_ANSWERS = {
    "incident_1": "structured_logging_would_have_caught_it",
    "incident_2": "tracing_would_have_localized_it",
    "incident_3": "predictive_monitor_would_have_caught_it_early",
    "incident_4": "already_delivered_uncorrectable",
}


def check():
    checks = []

    plan_complete = all(
        instrumentation_design_plan.get(c, {}).get("instrumentation_level") in VALID_INSTRUMENTATION_LEVELS
        and len(str(instrumentation_design_plan.get(c, {}).get("reasoning", "")).strip()) >= 20
        for c in INTAKENOTE_COMPONENTS
    )
    checks.append((
        "All 3 components have a valid instrumentation_level and real reasoning (20+ chars)",
        plan_complete,
    ))
    plan_correct = all(
        instrumentation_design_plan.get(c, {}).get("instrumentation_level") == v
        for c, v in CORRECT_INSTRUMENTATION_LEVELS.items()
    )
    checks.append((
        "All 3 instrumentation levels correctly assigned (architecture check)",
        plan_correct,
    ))

    expected_missing = log_entry_completeness_check(INTAKENOTE_LOG_ENTRY)
    checks.append((
        "intakenote_log_missing_fields correctly computed",
        intakenote_log_missing_fields == expected_missing,
    ))
    checks.append((
        "log_completeness_finding is a real, descriptive note (20+ chars), not a placeholder",
        len(log_completeness_finding.strip()) >= 20,
    ))

    expected_violations = validate_trace_span_ordering(INTAKENOTE_TRACE)
    checks.append((
        "intakenote_trace_violations correctly computed",
        intakenote_trace_violations == expected_violations,
    ))

    expected_decision = predictive_alert_decision(INTAKENOTE_FLAG_RATE_WINDOW)
    checks.append((
        "intakenote_alert_decision correctly computed",
        intakenote_alert_decision == expected_decision,
    ))
    checks.append((
        "alert_finding is a real, descriptive note (20+ chars), not a placeholder",
        len(alert_finding.strip()) >= 20,
    ))

    incidents_all_classified = all(
        incident_classifications.get(k, "").strip().lower() in VALID_INCIDENT_TYPES
        for k in INCIDENTS
    )
    checks.append((
        "All 4 incidents classified with a valid category",
        incidents_all_classified,
    ))
    incidents_correct = all(
        incident_classifications.get(k, "").strip().lower() == v
        for k, v in CORRECT_INCIDENT_ANSWERS.items()
    )
    checks.append((
        "All 4 incidents correctly classified (architecture check)",
        incidents_correct,
    ))

    return checks


def main():
    print("IntakeNote Observability-Instrumentation Design -- Structural Self-Check")
    print("=" * 70)
    checks = check()
    passed = 0
    for label, ok in checks:
        mark = "PASS" if ok else "FAIL"
        print(f"[{mark}] {label}")
        passed += int(ok)
    print("=" * 70)
    print(f"{passed}/{len(checks)} structural checks passed.")
    if passed == len(checks):
        print(
            "Structure is complete. This does NOT mean your reasoning is "
            "as strong as it could be -- compare against solution.py and "
            "self-grade with RUBRIC.md."
        )
    else:
        print("Fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
