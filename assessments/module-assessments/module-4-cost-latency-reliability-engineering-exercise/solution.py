"""
Module 4 Combined Assessment: Applied Cost/Latency/Reliability Engineering Exercise

Per docs/curriculum/CURRICULUM_MAP.md, Module 4's stated assessment is an
"applied cost/latency/reliability engineering exercise," spanning
Chapters 8 (cost), 9 (latency), and 10 (reliability). This is that
exercise: one system, all three disciplines applied together, plus a
cross-axis judgment none of the three individual chapters' own projects
tests alone -- deciding which of several real problems to fix first when
engineering time is limited.

See README.md for the full scenario. Fill in every TODO below, then run:

    python3 starter.py

to see a structural self-check. Compare your full response against
solution.py, then self-grade against RUBRIC.md.
"""

# ---------------------------------------------------------------------------
# Scenario: Pellham Shipping is a fictional parcel-shipping company. Its
# customer-facing chat tool "RouteBrief" answers live questions about a
# customer's shipment status. Three real, independent problems, one per
# axis this module covers:
#
#   COST: The same "where's my package" question, reworded slightly, gets
#   sent to the model fresh every time -- even when the underlying
#   tracking data hasn't changed in the last several minutes.
#
#   LATENCY: RouteBrief runs a 3-step pipeline (look up tracking data,
#   reason about any delay, draft a customer-friendly reply) and shows
#   nothing on screen until all three steps and the full reply are done.
#
#   RELIABILITY: The carrier-status lookup this pipeline depends on
#   occasionally times out or errors, and RouteBrief has no retry,
#   fallback, or circuit-breaker logic at all.
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# Part 1 (Chapter 8 -- cost) -- Use should_use_cache() below (already
# implemented) to decide whether RouteBrief should serve a repeated
# question from cache: the customer asked an equivalent question 4
# minutes ago, and Pellham's tracking data for a given shipment only
# actually changes about once every 15 minutes on average.
# ---------------------------------------------------------------------------
def should_use_cache(is_repeat_question, minutes_since_data_changed, cache_ttl_minutes):
    """A cached answer is safe to serve only if the question is a real
    repeat AND the underlying data is still within its own change
    cadence -- caching a repeat question against stale-enough data
    returns a wrong answer, not just a fast one."""
    return is_repeat_question and minutes_since_data_changed <= cache_ttl_minutes


# TODO 1: call should_use_cache() with is_repeat_question=True,
# minutes_since_data_changed=4, cache_ttl_minutes=15. Assign the result.
cost_cache_decision = should_use_cache(True, 4, 15)

# ---------------------------------------------------------------------------
# Part 2 (Chapter 9 -- latency) -- Use decide_streaming() below (already
# implemented) against RouteBrief's real pipeline features: it shows
# nothing until fully done, and its real measured total latency is 4.5
# seconds.
# ---------------------------------------------------------------------------
def decide_streaming(pipeline_features):
    if pipeline_features["shows_nothing_until_done"] and pipeline_features["total_latency_seconds"] > 1.0:
        return "stream_final_output"
    return "no_streaming_benefit"


ROUTEBRIEF_PIPELINE_FEATURES = {"shows_nothing_until_done": True, "total_latency_seconds": 4.5}

# TODO 2: assign the streaming decision for ROUTEBRIEF_PIPELINE_FEATURES.
latency_streaming_decision = decide_streaming(ROUTEBRIEF_PIPELINE_FEATURES)

# ---------------------------------------------------------------------------
# Part 3 (Chapter 10 -- reliability) -- Use decide_fallback() and
# circuit_should_trip() below (already implemented) against RouteBrief's
# carrier-status dependency: no secondary carrier-status provider is
# configured (secondary_model_available=False), the only cached status
# for this exact shipment is 25 minutes old
# (cached_response_age_minutes=25), the staleness tolerance for shipment
# status is 20 minutes (staleness_tolerance_minutes=20), real-time
# accuracy is NOT strictly required for a status chat reply
# (requires_real_time_accuracy=False) -- and the shared circuit breaker
# (failure_threshold=3) has just logged its 3rd consecutive failure.
# ---------------------------------------------------------------------------
def decide_fallback(secondary_model_available, cached_response_age_minutes,
                     staleness_tolerance_minutes, requires_real_time_accuracy):
    if requires_real_time_accuracy:
        return "clear_failure"
    if secondary_model_available:
        return "secondary_model"
    if cached_response_age_minutes is not None and cached_response_age_minutes <= staleness_tolerance_minutes:
        return "cached_response"
    return "clear_failure"


def circuit_should_trip(consecutive_failures, failure_threshold):
    return consecutive_failures >= failure_threshold


# TODO 3a: call decide_fallback() with the parameters described above.
reliability_fallback_decision = decide_fallback(False, 25, 20, False)

# TODO 3b: call circuit_should_trip(3, 3).
reliability_circuit_should_trip = circuit_should_trip(3, 3)

# ---------------------------------------------------------------------------
# Part 4 (cross-axis synthesis) -- Pellham's engineering team has limited
# time this sprint and can fix only one of the three problems first. Use
# rank_fix_priority() below (already implemented) against the real,
# measured monthly-incident and customer-impact-severity fixture data for
# all three problems to compute the correct fix order, then write a real,
# descriptive justification (30+ characters) naming why the computed
# top-priority problem outranks the other two -- referencing the actual
# numbers, not a generic "reliability always comes first" assumption.
# ---------------------------------------------------------------------------
PROBLEM_IMPACT = {
    "cost_gap": {"monthly_incidents": 150, "severity": 1},
    "latency_gap": {"monthly_incidents": 50, "severity": 6},
    "reliability_gap": {"monthly_incidents": 15, "severity": 8},
}


def rank_fix_priority(problem_impact):
    """Ranks problems by monthly_incidents * severity, descending --
    a real, computed priority, not an assumed axis ordering. Ties broken
    alphabetically by key for determinism."""
    scored = [
        (key, data["monthly_incidents"] * data["severity"])
        for key, data in problem_impact.items()
    ]
    scored.sort(key=lambda pair: (-pair[1], pair[0]))
    return [key for key, _ in scored]


# TODO 4a: call rank_fix_priority(PROBLEM_IMPACT). Assign the result.
fix_priority_order = rank_fix_priority(PROBLEM_IMPACT)

# TODO 4b: a real, descriptive justification (30+ characters) naming the
# actual computed scores and why the top-ranked problem wins.
fix_priority_justification = (
    "Ranked by monthly_incidents * severity: latency_gap scores 50*6=300, "
    "cost_gap scores 150*1=150, and reliability_gap scores 15*8=120. Even "
    "though reliability failures are individually the most severe, they are "
    "rare enough this sprint (15/month) that latency_gap's combination of "
    "high frequency (50/month) and real severity (6) produces the largest "
    "total customer impact, so it is the correct problem to fix first."
)


# ===========================================================================
# Structural self-check -- do not need to edit anything below this line.
# ===========================================================================

def check():
    checks = []

    expected_cache = should_use_cache(True, 4, 15)
    checks.append((
        "cost_cache_decision correctly computed",
        cost_cache_decision == expected_cache,
    ))

    expected_streaming = decide_streaming(ROUTEBRIEF_PIPELINE_FEATURES)
    checks.append((
        "latency_streaming_decision correctly computed",
        latency_streaming_decision == expected_streaming,
    ))

    expected_fallback = decide_fallback(False, 25, 20, False)
    checks.append((
        "reliability_fallback_decision correctly computed",
        reliability_fallback_decision == expected_fallback,
    ))
    expected_trip = circuit_should_trip(3, 3)
    checks.append((
        "reliability_circuit_should_trip correctly computed",
        reliability_circuit_should_trip == expected_trip,
    ))

    expected_order = rank_fix_priority(PROBLEM_IMPACT)
    checks.append((
        "fix_priority_order correctly computed (real, ranked priority)",
        fix_priority_order == expected_order,
    ))
    checks.append((
        "fix_priority_justification is a real, descriptive note (30+ chars), not a placeholder",
        len(fix_priority_justification.strip()) >= 30,
    ))

    return checks


def main():
    print("Module 4 Combined Assessment -- Structural Self-Check")
    print("=" * 60)
    checks = check()
    passed = 0
    for label, ok in checks:
        mark = "PASS" if ok else "FAIL"
        print(f"[{mark}] {label}")
        passed += int(ok)
    print("=" * 60)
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
