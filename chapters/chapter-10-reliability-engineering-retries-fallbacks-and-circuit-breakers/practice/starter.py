"""
Chapter 10 Practice Bank: Reliability Engineering: Retries, Fallbacks, and Circuit Breakers

Eight short, independent scenarios, each its own fictional system -- none
of them Pikeman Freight Underwriters/BindLine (the lesson) or Loxley
Community Bank/LedgerAssist (the exercises) again. Each scenario is a few
sentences and one judgment call about this chapter's reliability-
engineering discipline. The point isn't depth on one system -- it's speed
and accuracy across many different systems, the way triaging a real
reliability incident actually feels.

Fill in each TODO below, then run:

    python3 starter.py
"""

# ---------------------------------------------------------------------------
# Scenario 1 -- Wetherby Textile Mills. "LoomLog" logs an HTTP 429
# response from its model provider after a burst of quality-control
# report requests -- the provider is asking callers to slow down, not
# reporting anything wrong with the request itself. Classify: "retryable"
# or "not_retryable"?
# ---------------------------------------------------------------------------
scenario_1_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 2 (judgment) -- Farleigh Orchards. "HarvestNote" drafts a daily
# yield summary for a farm manager to read the next morning -- nobody is
# waiting on it live. The primary model is unavailable; a secondary model
# is configured and available, and a cached summary from three days ago
# also exists. Given this chapter's fallback discipline (prefer a working
# secondary model over a stale cache when one is available), which
# fallback should HarvestNote use? Answer "secondary_model" or
# "cached_response".
# ---------------------------------------------------------------------------
scenario_2_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 3 -- Duncliffe Media Group. "ClipTag" has a circuit breaker
# with failure_threshold=5. It has just logged its 5th consecutive
# failure calling its tagging model, with zero successes in between.
# Classify: "should_trip" or "should_not_trip"?
# ---------------------------------------------------------------------------
scenario_3_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 4 -- Crowmarsh Analytics. "MetricBrief" has a circuit breaker
# with failure_threshold=8. It has logged 2 failures, with several
# successful calls in between resetting its consecutive-failure count each
# time. Classify: "should_trip" or "should_not_trip"?
# ---------------------------------------------------------------------------
scenario_4_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 5 (judgment) -- Stonecrop Veterinary Labs. "ChartDraft" gets a
# real HTTP 400 back from its provider: the request's JSON is malformed
# because of a bug in ChartDraft's own request-building code, not
# anything about the specific patient record. An engineer proposes
# retrying this exact failed request five more times with exponential
# backoff, reasoning that "backoff makes any retry safer." Is that
# reasoning correct for this specific failure? Answer "yes" or "no".
# ---------------------------------------------------------------------------
scenario_5_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 6 (production-gear) -- Halcombe Ferry Lines. "SailPlan" needs
# to compute the delay before its 4th retry attempt, with a base_delay of
# 0.1 seconds. Use exponential_backoff_delay() below (already implemented)
# to compute it.
# ---------------------------------------------------------------------------
def exponential_backoff_delay(attempt, base_delay):
    return base_delay * (2 ** (attempt - 1))


scenario_6_answer = None  # TODO: float, call exponential_backoff_delay(4, 0.1)

# ---------------------------------------------------------------------------
# Scenario 7 (production-gear) -- Wickmoor Underwriters. "PolicyDraft" has
# a circuit breaker with failure_threshold=6, and has just logged its 6th
# consecutive failure. Use circuit_should_trip() below (already
# implemented) to decide whether the breaker should trip.
# ---------------------------------------------------------------------------
def circuit_should_trip(consecutive_failures, failure_threshold):
    return consecutive_failures >= failure_threshold


scenario_7_answer = None  # TODO: bool, call circuit_should_trip(6, 6)

# ---------------------------------------------------------------------------
# Scenario 8 (production-gear) -- Barrowfield Machine Works. Put these
# four steps of this chapter's reliability-engineering method back into
# the correct order (write the letters as a list, e.g. ["p", "q", "r", "s"]):
#   p. Fall back deliberately and honestly once the retry limit is hit.
#   q. Classify every failure as retryable or not before writing any
#      retry logic.
#   r. Give the system shared, cross-caller awareness (a circuit breaker)
#      of a dependency's health once retries are exhausted.
#   s. Retry only the retryable failures, with exponential backoff plus
#      jitter and a real attempt limit.
# ---------------------------------------------------------------------------
scenario_8_order = []  # TODO: list of 4 letters in the correct order


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def score():
    results = []
    results.append(("Scenario 1 (Wetherby Textile Mills)", scenario_1_answer.strip().lower() == "retryable", 1))
    results.append(("Scenario 2 (Farleigh Orchards, judgment)", scenario_2_answer.strip().lower() == "secondary_model", 1))
    results.append(("Scenario 3 (Duncliffe Media Group)", scenario_3_answer.strip().lower() == "should_trip", 1))
    results.append(("Scenario 4 (Crowmarsh Analytics)", scenario_4_answer.strip().lower() == "should_not_trip", 1))
    results.append(("Scenario 5 (Stonecrop Veterinary Labs, judgment)", scenario_5_answer.strip().lower() == "no", 1))
    expected_6 = exponential_backoff_delay(4, 0.1)
    results.append(("Scenario 6 (Halcombe Ferry Lines)", scenario_6_answer is not None and abs(scenario_6_answer - expected_6) < 1e-9, 1))
    expected_7 = circuit_should_trip(6, 6)
    results.append(("Scenario 7 (Wickmoor Underwriters)", scenario_7_answer == expected_7, 1))
    results.append(("Scenario 8 (Barrowfield Machine Works)", [x.strip().lower() for x in scenario_8_order] == ["q", "s", "r", "p"], 1))
    return results


def main():
    print("Chapter 10 Practice Bank -- Score Report")
    print("=" * 60)
    results = score()
    total_correct = 0
    total_possible = 0
    for label, correct, possible in results:
        total_correct += int(correct) * possible
        total_possible += possible
        mark = "PASS" if correct else "FAIL"
        print(f"{label}: {mark}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    if total_possible and total_correct == total_possible:
        print("Perfect score -- every scenario correctly diagnosed.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
