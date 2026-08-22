"""
Chapter 12 Exercises: Observability for LLM Systems

Scenario for these exercises (deliberately different from the lesson's
Thorncastle Digital Commerce/TicketFlow hook, so you apply the discipline
fresh, not just recall the lesson's answers):

    Galewood Freight Solutions is a fictional regional freight brokerage.
    Its tool "DispatchNote" drafts load-assignment notes for dispatchers
    from a carrier's real-time capacity feed. Engineering is retrofitting
    DispatchNote's observability after a near-miss where a degraded
    output went unnoticed for hours because nothing about the pipeline
    was structured, traced, or trend-monitored.

Fill in every TODO below, then run this file:

    python3 starter.py

to see your score. Compare against solution.py for reference answers.
"""

# ---------------------------------------------------------------------------
# Exercise 1 (judgment) -- Log schema completeness. For each DispatchNote
# log entry described below, decide "complete" or "incomplete" against this
# chapter's 8-field required schema (request_id, timestamp, prompt_version,
# model_version, latency_ms, cost_usd, status, output_excerpt).
# ---------------------------------------------------------------------------
EXERCISE_1_SCENARIOS = {
    "entry_full": "Every one of the 8 required fields is present and populated with a real, non-empty value.",
    "entry_missing_model_version": "All 8 fields are present, but model_version is None -- the model that actually answered this call was never recorded.",
    "entry_missing_output": "All 8 fields are present, but output_excerpt is an empty string -- nothing about what the call actually returned was captured.",
    "entry_flat_text_style": "The only thing recorded is a single string: 'load assigned ok, 0.9s' -- none of the 8 required fields exist as distinct data at all.",
}

# TODO 1: fill in "complete" or "incomplete" for each scenario.
exercise_1_answers = {
    "entry_full": "",                     # TODO
    "entry_missing_model_version": "",    # TODO
    "entry_missing_output": "",           # TODO
    "entry_flat_text_style": "",          # TODO
}

# ---------------------------------------------------------------------------
# Exercise 2 (judgment) -- Trace-step ordering validity. For each trace
# scenario below, decide "valid" or "invalid" per this chapter's ordering
# rules (a child span can't start before its parent, can't end after its
# parent, and sibling spans that are supposed to be sequential can't
# overlap).
# ---------------------------------------------------------------------------
EXERCISE_2_SCENARIOS = {
    "trace_clean_sequential": "A root span wraps three child spans that run one after another with no gaps and no overlaps, each fully contained within the root span's own start and end time.",
    "trace_overlapping_siblings": "Two sibling child spans, both supposed to be sequential steps, have overlapping start/end times -- the second one starts before the first one finishes.",
    "trace_child_starts_before_parent": "A child span's recorded start timestamp is earlier than its own parent span's start timestamp.",
    "trace_child_ends_after_parent": "A child span's recorded end timestamp is later than its own parent span's end timestamp.",
}

# TODO 2: fill in "valid" or "invalid" for each scenario.
exercise_2_answers = {
    "trace_clean_sequential": "",              # TODO
    "trace_overlapping_siblings": "",           # TODO
    "trace_child_starts_before_parent": "",     # TODO
    "trace_child_ends_after_parent": "",        # TODO
}

# ---------------------------------------------------------------------------
# Exercise 3 (judgment) -- Predictive vs. reactive monitoring. For each
# monitor described below, decide "predictive" (built on a trend, catches a
# developing problem before a hard ceiling is crossed) or "reactive" (only
# responds to something that has already happened or already crossed a
# fixed threshold).
# ---------------------------------------------------------------------------
EXERCISE_3_SCENARIOS = {
    "monitor_fixed_threshold_5pct": "An alert fires only once the error rate has already reached or exceeded a fixed 5% threshold.",
    "monitor_trend_slope_check": "An alert fires when the error rate's recent trend is rising fast enough to cross the ceiling soon, even while it is still comfortably under that ceiling right now.",
    "monitor_hourly_dashboard_no_alert": "A dashboard shows the current aggregate error rate, refreshed once an hour, with no alert of any kind -- someone has to be looking at it and interpreting the number themselves.",
    "monitor_impending_saturation_prediction": "A monitor projects, from the current fill-rate trend, that a disk will run out of space in approximately 4 hours if nothing changes.",
}

# TODO 3: fill in "predictive" or "reactive" for each scenario.
exercise_3_answers = {
    "monitor_fixed_threshold_5pct": "",             # TODO
    "monitor_trend_slope_check": "",                # TODO
    "monitor_hourly_dashboard_no_alert": "",         # TODO
    "monitor_impending_saturation_prediction": "",   # TODO
}

# ---------------------------------------------------------------------------
# Exercise 4 (production-gear) -- Log completeness arithmetic. Use
# log_entry_completeness_check() below (already implemented) against this
# real DispatchNote log entry, which is missing cost_usd and has an empty
# output_excerpt.
# ---------------------------------------------------------------------------
REQUIRED_LOG_FIELDS = {"request_id", "timestamp", "prompt_version", "model_version",
                        "latency_ms", "cost_usd", "status", "output_excerpt"}

def log_entry_completeness_check(entry):
    return sorted(f for f in REQUIRED_LOG_FIELDS if entry.get(f) in (None, ""))


DISPATCHNOTE_LOG_ENTRY = {
    "request_id": "dn-4471", "timestamp": 1787400000.0,
    "prompt_version": "v3", "model_version": "llama3.2:latest",
    "latency_ms": 940, "cost_usd": None, "status": "ok",
    "output_excerpt": "",
}

# TODO 4: call log_entry_completeness_check() on DISPATCHNOTE_LOG_ENTRY and
# assign the result.
exercise_4_missing_fields = None  # TODO: list of str

# ---------------------------------------------------------------------------
# Exercise 5 (production-gear) -- Trace-ordering arithmetic. Use
# validate_trace_span_ordering() below (already implemented) against this
# real trace, which has one real overlap between two supposedly-sequential
# sibling steps.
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


DISPATCHNOTE_TRACE = [
    {"span_id": "root", "step_name": "handle_request", "start_ts": 0.0, "end_ts": 3.0, "parent_span_id": None},
    {"span_id": "s1", "step_name": "read_capacity_feed", "start_ts": 0.0, "end_ts": 1.4, "parent_span_id": "root"},
    {"span_id": "s2", "step_name": "draft_note", "start_ts": 1.0, "end_ts": 2.9, "parent_span_id": "root"},
]

# TODO 5: call validate_trace_span_ordering() on DISPATCHNOTE_TRACE and
# assign the result.
exercise_5_violations = None  # TODO: list of str

# ---------------------------------------------------------------------------
# Exercise 6 (production-gear) -- Predictive alert decision. Use
# predictive_alert_decision() below (already implemented) against
# DispatchNote's real recent error-rate window: [0.010, 0.015, 0.021,
# 0.027, 0.033] (five consecutive hourly readings, still under the 5% hard
# ceiling but clearly climbing).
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


DISPATCHNOTE_ERROR_WINDOW = [0.010, 0.015, 0.021, 0.027, 0.033]

# TODO 6: call predictive_alert_decision() on DISPATCHNOTE_ERROR_WINDOW and
# assign the result.
exercise_6_decision = None  # TODO: str

# ---------------------------------------------------------------------------
# Exercise 7 (production-gear) -- Alert-threshold arithmetic (cost anomaly).
# Use is_cost_anomaly() below (already implemented) to decide whether
# DispatchNote's current hourly cost ($51.00) is an anomaly against a
# 30-day baseline mean of $40.00 and a baseline standard deviation of $3.00.
# ---------------------------------------------------------------------------
def is_cost_anomaly(current_cost, baseline_mean, baseline_stdev, z_threshold=3.0):
    if baseline_stdev <= 0:
        return current_cost > baseline_mean * 1.5
    z = (current_cost - baseline_mean) / baseline_stdev
    return z >= z_threshold


# TODO 7: call is_cost_anomaly() with current_cost=51.0, baseline_mean=40.0,
# baseline_stdev=3.0, and assign the result.
exercise_7_is_anomaly = None  # TODO: bool

# ---------------------------------------------------------------------------
# Exercise 8 (production-gear) -- Method ordering. Given the four steps
# below out of order, put them back in this chapter's correct order (write
# the letters as a list, e.g. ["b", "a", "d", "c"]).
#   a. Trace, don't just time -- record per-step spans, not just one
#      end-to-end latency number.
#   b. Log every LLM call with a real, defined schema.
#   c. Build at least one monitor on a real trend, not just a
#      point-in-time threshold.
#   d. Correlate every step of a multi-step pipeline with one shared
#      request ID.
# ---------------------------------------------------------------------------
exercise_8_order = []  # TODO: list of 4 letters in the correct order


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def score_exercise_1():
    key = {
        "entry_full": "complete",
        "entry_missing_model_version": "incomplete",
        "entry_missing_output": "incomplete",
        "entry_flat_text_style": "incomplete",
    }
    correct = sum(1 for k, v in key.items() if exercise_1_answers.get(k, "").strip().lower() == v)
    return correct, len(key)


def score_exercise_2():
    key = {
        "trace_clean_sequential": "valid",
        "trace_overlapping_siblings": "invalid",
        "trace_child_starts_before_parent": "invalid",
        "trace_child_ends_after_parent": "invalid",
    }
    correct = sum(1 for k, v in key.items() if exercise_2_answers.get(k, "").strip().lower() == v)
    return correct, len(key)


def score_exercise_3():
    key = {
        "monitor_fixed_threshold_5pct": "reactive",
        "monitor_trend_slope_check": "predictive",
        "monitor_hourly_dashboard_no_alert": "reactive",
        "monitor_impending_saturation_prediction": "predictive",
    }
    correct = sum(1 for k, v in key.items() if exercise_3_answers.get(k, "").strip().lower() == v)
    return correct, len(key)


def score_exercise_4():
    expected = log_entry_completeness_check(DISPATCHNOTE_LOG_ENTRY)
    correct = exercise_4_missing_fields == expected
    return int(correct), 1


def score_exercise_5():
    expected = validate_trace_span_ordering(DISPATCHNOTE_TRACE)
    correct = exercise_5_violations == expected
    return int(correct), 1


def score_exercise_6():
    expected = predictive_alert_decision(DISPATCHNOTE_ERROR_WINDOW)
    correct = exercise_6_decision == expected
    return int(correct), 1


def score_exercise_7():
    expected = is_cost_anomaly(51.0, 40.0, 3.0)
    correct = exercise_7_is_anomaly == expected
    return int(correct), 1


def score_exercise_8():
    key = ["b", "d", "a", "c"]
    correct = 1 if [x.strip().lower() for x in exercise_8_order] == key else 0
    return correct, 1


def main():
    exercises = [
        ("Exercise 1 -- log schema completeness judgment", score_exercise_1),
        ("Exercise 2 -- trace-step ordering validity judgment", score_exercise_2),
        ("Exercise 3 -- predictive vs. reactive monitoring judgment", score_exercise_3),
        ("Exercise 4 -- log completeness arithmetic", score_exercise_4),
        ("Exercise 5 -- trace-ordering arithmetic", score_exercise_5),
        ("Exercise 6 -- predictive alert decision", score_exercise_6),
        ("Exercise 7 -- alert-threshold arithmetic (cost anomaly)", score_exercise_7),
        ("Exercise 8 -- method ordering", score_exercise_8),
    ]

    total_correct = 0
    total_possible = 0
    print("Chapter 12 Exercises -- Score Report")
    print("=" * 60)
    for label, fn in exercises:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    if total_possible and total_correct == total_possible:
        print("Perfect score -- DispatchNote's observability logic is fully reasoned through.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
