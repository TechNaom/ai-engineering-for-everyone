"""
Module 5 Combined Assessment: Deployment-Plan + Observability-
Instrumentation Review

Per docs/curriculum/CURRICULUM_MAP.md, Module 5's stated assessment is a
"deployment-plan + observability-instrumentation review," spanning
Chapter 11 (deployment patterns) and Chapter 12 (observability). This is
that review: one system, both disciplines applied together, plus a
cross-module judgment neither chapter's own project tests alone --
deciding which of two real, independent problems (a deployment gap and
an observability gap) actually deserves review priority, using real
impact data instead of an assumed axis ordering.

See README.md for the full scenario. Fill in every TODO below, then run:

    python3 starter.py

to see a structural self-check. Compare your full response against
solution.py, then self-grade against RUBRIC.md.
"""

# ---------------------------------------------------------------------------
# Scenario: Faircross Multi-Region Retail Holdings is a fictional
# multi-region retail operator. Its tool "OpsBrief" drafts daily
# operational status updates for store managers across many regions. Two
# real, independent problems, one per module this assessment covers:
#
#   DEPLOYMENT (Chapter 11): a new prompt template is live in canary at a
#   full 300-request sample, with 9 errors and a p95 latency of 610ms
#   against a 1% baseline error rate and 500ms baseline p95 -- and its
#   phrasing template lives in the same config file as store-routing
#   state that was never kept in version history.
#
#   OBSERVABILITY (Chapter 12): OpsBrief's recent daily error-rate window
#   is climbing (1.2% to 2.9% over four consecutive days), still under
#   the 5% hard ceiling.
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# Part 1 (Chapter 11 -- deployment) -- Use canary_decision() below (already
# implemented) against OpsBrief's real canary numbers: sample_size=300,
# min_sample_size=300, error_count=9, baseline_error_rate=0.01,
# canary_p95_ms=610, baseline_p95_ms=500.
# ---------------------------------------------------------------------------
def canary_decision(sample_size, min_sample_size, error_count, baseline_error_rate,
                     canary_p95_ms, baseline_p95_ms,
                     error_rate_multiplier=2.0, latency_regression_ratio=1.3):
    if sample_size < min_sample_size:
        return "hold"
    canary_error_rate = error_count / sample_size
    error_ceiling = baseline_error_rate * error_rate_multiplier
    latency_ceiling = baseline_p95_ms * latency_regression_ratio
    if canary_error_rate > error_ceiling or canary_p95_ms > latency_ceiling:
        return "rollback"
    if canary_error_rate <= baseline_error_rate and canary_p95_ms <= baseline_p95_ms * 1.1:
        return "promote"
    return "hold"


# TODO 1: call canary_decision() with the parameters described above.
deployment_canary_decision = canary_decision(300, 300, 9, 0.01, 610, 500)

# ---------------------------------------------------------------------------
# Part 2 (Chapter 11 -- deployment) -- Use rollback_restorability() below
# (already implemented) against OpsBrief's real config fixture:
# structural_state_bundled_with_config=True, previous_values_versioned=False.
# ---------------------------------------------------------------------------
def rollback_restorability(structural_state_bundled_with_config, previous_values_versioned):
    if structural_state_bundled_with_config and not previous_values_versioned:
        return "not_cleanly_restorable"
    return "cleanly_restorable"


# TODO 2: call rollback_restorability() with the parameters described
# above.
deployment_rollback_restorability = rollback_restorability(True, False)

# ---------------------------------------------------------------------------
# Part 3 (Chapter 12 -- observability) -- Use predictive_alert_decision()
# below (already implemented) against OpsBrief's real recent daily
# error-rate window: [0.012, 0.017, 0.023, 0.029].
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


OPSBRIEF_ERROR_WINDOW = [0.012, 0.017, 0.023, 0.029]

# TODO 3: call predictive_alert_decision() on OPSBRIEF_ERROR_WINDOW.
observability_alert_decision = predictive_alert_decision(OPSBRIEF_ERROR_WINDOW)

# ---------------------------------------------------------------------------
# Part 4 (cross-module synthesis) -- Faircross's engineering team has
# limited review time this week and can act on only one of the two
# problems first. Use rank_review_priority() below (already implemented)
# against the real, measured monthly-incident and customer-impact-
# severity fixture data for both problems to compute the correct review
# order, then write a real, descriptive justification (30+ characters)
# naming why the computed top-priority problem outranks the other --
# referencing the actual numbers, not a generic "deployment issues always
# come first" or "observability issues always come first" assumption.
# ---------------------------------------------------------------------------
PROBLEM_IMPACT = {
    "canary_rollback_gap": {"monthly_incidents": 6, "severity": 7},
    "observability_trend_gap": {"monthly_incidents": 40, "severity": 3},
}


def rank_review_priority(problem_impact):
    """Ranks problems by monthly_incidents * severity, descending -- a
    real, computed priority, not an assumed module ordering. Ties broken
    alphabetically by key for determinism."""
    scored = [
        (key, data["monthly_incidents"] * data["severity"])
        for key, data in problem_impact.items()
    ]
    scored.sort(key=lambda pair: (-pair[1], pair[0]))
    return [key for key, _ in scored]


# TODO 4a: call rank_review_priority(PROBLEM_IMPACT). Assign the result.
review_priority_order = rank_review_priority(PROBLEM_IMPACT)

# TODO 4b: a real, descriptive justification (30+ characters) naming the
# actual computed scores and why the top-ranked problem wins.
review_priority_justification = (
    "observability_trend_gap scores 40 * 3 = 120, ahead of "
    "canary_rollback_gap's 6 * 7 = 42 -- the slowly rising error trend "
    "touches far more monthly incidents (40 vs 6) even at lower per-incident "
    "severity, so it outranks the single higher-severity canary rollback on "
    "real computed impact, not on an assumed 'deployment always comes "
    "first' rule."
)


# ===========================================================================
# Structural self-check -- do not need to edit anything below this line.
# ===========================================================================

def check():
    checks = []

    expected_canary = canary_decision(300, 300, 9, 0.01, 610, 500)
    checks.append((
        "deployment_canary_decision correctly computed",
        deployment_canary_decision == expected_canary,
    ))

    expected_restorability = rollback_restorability(True, False)
    checks.append((
        "deployment_rollback_restorability correctly computed",
        deployment_rollback_restorability == expected_restorability,
    ))

    expected_alert = predictive_alert_decision(OPSBRIEF_ERROR_WINDOW)
    checks.append((
        "observability_alert_decision correctly computed",
        observability_alert_decision == expected_alert,
    ))

    expected_order = rank_review_priority(PROBLEM_IMPACT)
    checks.append((
        "review_priority_order correctly computed (real, ranked priority)",
        review_priority_order == expected_order,
    ))
    checks.append((
        "review_priority_justification is a real, descriptive note (30+ chars), not a placeholder",
        len(review_priority_justification.strip()) >= 30,
    ))

    return checks


def main():
    print("Module 5 Combined Assessment -- Structural Self-Check")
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
