"""
Chapter 10 Exercises: Reliability Engineering: Retries, Fallbacks, and Circuit Breakers

Scenario for these exercises (deliberately different from the lesson's
Pikeman Freight Underwriters/BindLine hook, so you apply the discipline
fresh, not just recall the lesson's answers):

    Loxley Community Bank is a fictional retail bank. Its teller-facing
    tool "LedgerAssist" drafts account-balance inquiry responses and
    dispute-resolution summaries while a customer stands at the counter.
    Engineering is retrofitting LedgerAssist with real retry, fallback,
    and circuit-breaker logic after a string of small incidents -- none
    catastrophic on their own, but each one a real gap in exactly one of
    this chapter's three disciplines.

Fill in every TODO below, then run this file:

    python3 starter.py

to see your score. Compare against solution.py for reference answers.
"""

# ---------------------------------------------------------------------------
# Exercise 1 -- Retryable-vs-not classification. For each symptom below,
# decide whether the underlying failure is "retryable" (transient -- a
# second attempt has a real chance of succeeding) or "not_retryable"
# (deterministic -- it will fail identically every time).
# ---------------------------------------------------------------------------
EXERCISE_1_SYMPTOMS = {
    "symptom_rate_limited": "LedgerAssist's call returns HTTP 429 -- the bank's own request volume briefly exceeded the provider's rate limit.",
    "symptom_bad_account_format": "A teller's dispute-summary request includes an account number in a format the API schema rejects outright with HTTP 400 -- the same account number will produce the same 400 every time until it's reformatted.",
    "symptom_provider_5xx": "The provider returns HTTP 503 with a message indicating temporary internal overload.",
    "symptom_wrong_api_key": "LedgerAssist's request uses an API key that was revoked yesterday -- every request with this key returns HTTP 401.",
}

# TODO 1: fill in "retryable" or "not_retryable" for each symptom.
exercise_1_answers = {
    "symptom_rate_limited": "retryable",
    "symptom_bad_account_format": "not_retryable",
    "symptom_provider_5xx": "retryable",
    "symptom_wrong_api_key": "not_retryable",
}

# ---------------------------------------------------------------------------
# Exercise 2 -- Fallback-choice judgment. For each scenario below, decide
# which fallback this chapter's discipline argues for: "secondary_model"
# (a different, available model), "cached_response" (a recent, still-
# fresh-enough prior answer), or "clear_failure" (tell the teller plainly,
# rather than guess).
# ---------------------------------------------------------------------------
EXERCISE_2_SCENARIOS = {
    "scenario_secondary_ready": "The primary model is down. A secondary model from a different provider is configured, available, and has handled dispute summaries acceptably in testing.",
    "scenario_stale_balance_risk": "The primary model is down. The only cached response for this exact customer's balance inquiry is six hours old, and the customer's balance may have changed since then -- an inquiry response is about the customer's real, current money.",
    "scenario_no_secondary_no_cache": "The primary model is down, no secondary model is configured, and there is no relevant cached response for this specific request.",
    "scenario_fresh_cache_ok": "The primary model is down. A cached response for this exact static disclosure-language request is 90 seconds old, well within the tolerance for text that doesn't change minute to minute.",
}

# TODO 2: fill in "secondary_model", "cached_response", or "clear_failure"
# for each scenario.
exercise_2_answers = {
    "scenario_secondary_ready": "secondary_model",
    "scenario_stale_balance_risk": "clear_failure",
    "scenario_no_secondary_no_cache": "clear_failure",
    "scenario_fresh_cache_ok": "cached_response",
}

# ---------------------------------------------------------------------------
# Exercise 3 -- Circuit-breaker-trip judgment. For each scenario below,
# decide "should_trip" (the breaker should move to Open) or
# "should_not_trip" (it should stay Closed).
# ---------------------------------------------------------------------------
EXERCISE_3_SCENARIOS = {
    "scenario_one_off_failure": "failure_threshold is 5. LedgerAssist has seen exactly 1 failure in the current window; the rest of its recent calls succeeded.",
    "scenario_threshold_hit": "failure_threshold is 3. LedgerAssist has seen 3 consecutive failures in a row, with no successes in between.",
    "scenario_below_threshold": "failure_threshold is 10. LedgerAssist has seen 4 consecutive failures.",
    "scenario_half_open_fails": "The breaker is in Half-Open state (after a cooldown) and its one trial call just failed.",
}

# TODO 3: fill in "should_trip" or "should_not_trip" for each scenario.
exercise_3_answers = {
    "scenario_one_off_failure": "should_not_trip",
    "scenario_threshold_hit": "should_trip",
    "scenario_below_threshold": "should_not_trip",
    "scenario_half_open_fails": "should_trip",
}

# ---------------------------------------------------------------------------
# Exercise 4 (production-gear) -- Exponential backoff arithmetic. Use
# exponential_backoff_delay() below (already implemented) to compute the
# delay (in seconds, no jitter) LedgerAssist should wait before its 3rd
# retry attempt, with a base_delay of 0.25 seconds.
# ---------------------------------------------------------------------------
def exponential_backoff_delay(attempt, base_delay):
    """attempt is 1-indexed: attempt 1 is the first retry. Delay doubles
    each attempt: base_delay * 2^(attempt-1)."""
    return base_delay * (2 ** (attempt - 1))


# TODO 4: call exponential_backoff_delay() for attempt=3, base_delay=0.25,
# and assign the result.
exercise_4_delay_seconds = exponential_backoff_delay(3, 0.25)

# ---------------------------------------------------------------------------
# Exercise 5 (production-gear) -- Retryable classification via function.
# Use is_retryable() below (already implemented) to classify a
# "connection_reset" failure LedgerAssist just logged.
# ---------------------------------------------------------------------------
def is_retryable(error_kind):
    RETRYABLE = {"timeout", "rate_limited", "connection_reset", "server_error_5xx"}
    NOT_RETRYABLE = {"invalid_request_400", "model_not_found_404", "auth_error_401"}
    if error_kind in RETRYABLE:
        return True
    if error_kind in NOT_RETRYABLE:
        return False
    raise ValueError(f"unclassified error kind: {error_kind}")


# TODO 5: call is_retryable() with "connection_reset" and assign the result.
exercise_5_is_retryable = is_retryable("connection_reset")

# ---------------------------------------------------------------------------
# Exercise 6 (production-gear) -- Circuit-breaker threshold arithmetic. Use
# circuit_should_trip() below (already implemented) to decide whether a
# breaker with failure_threshold=4 should trip after LedgerAssist logs 4
# consecutive failures.
# ---------------------------------------------------------------------------
def circuit_should_trip(consecutive_failures, failure_threshold):
    return consecutive_failures >= failure_threshold


# TODO 6: call circuit_should_trip() with consecutive_failures=4,
# failure_threshold=4, and assign the result.
exercise_6_should_trip = circuit_should_trip(4, 4)

# ---------------------------------------------------------------------------
# Exercise 7 (production-gear) -- Fallback decision via function. Use
# decide_fallback() below (already implemented) to decide the fallback for
# a balance inquiry where the primary is down, no secondary model is
# configured (secondary_model_available=False), a cached response exists
# that is 45 minutes old (cached_response_age_minutes=45), the staleness
# tolerance for balance inquiries is 10 minutes
# (staleness_tolerance_minutes=10), and real-time accuracy is required
# (requires_real_time_accuracy=True) because it's about the customer's
# real, current money.
# ---------------------------------------------------------------------------
def decide_fallback(secondary_model_available, cached_response_age_minutes,
                     staleness_tolerance_minutes, requires_real_time_accuracy):
    """Chooses a fallback path given the real state of what's available.
    Real-time-accuracy requirements override everything else -- a wrong
    or stale answer about real-time state is worse than an honest
    failure. Otherwise prefer a secondary model, then a cache that's
    still within tolerance, then fall back to a clear failure."""
    if requires_real_time_accuracy:
        return "clear_failure"
    if secondary_model_available:
        return "secondary_model"
    if cached_response_age_minutes is not None and cached_response_age_minutes <= staleness_tolerance_minutes:
        return "cached_response"
    return "clear_failure"


# TODO 7: call decide_fallback() with the parameters described above and
# assign the result.
exercise_7_fallback_decision = decide_fallback(False, 45, 10, True)

# ---------------------------------------------------------------------------
# Exercise 8 (production-gear) -- Method ordering. Given the four steps
# below out of order, put them back in this chapter's correct order
# (write the letters as a list, e.g. ["b", "a", "d", "c"]).
#   a. Retry only the retryable failures, with exponential backoff plus
#      jitter and a real attempt limit.
#   b. Classify every failure as retryable or not before writing any
#      retry logic.
#   c. Give the system shared, cross-caller awareness (a circuit breaker)
#      of a dependency's health once retries are exhausted.
#   d. Fall back deliberately and honestly once the retry limit is hit.
# ---------------------------------------------------------------------------
exercise_8_order = ["b", "a", "c", "d"]


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def score_exercise_1():
    key = {
        "symptom_rate_limited": "retryable",
        "symptom_bad_account_format": "not_retryable",
        "symptom_provider_5xx": "retryable",
        "symptom_wrong_api_key": "not_retryable",
    }
    correct = sum(
        1 for k, v in key.items()
        if exercise_1_answers.get(k, "").strip().lower() == v
    )
    return correct, len(key)


def score_exercise_2():
    key = {
        "scenario_secondary_ready": "secondary_model",
        "scenario_stale_balance_risk": "clear_failure",
        "scenario_no_secondary_no_cache": "clear_failure",
        "scenario_fresh_cache_ok": "cached_response",
    }
    correct = sum(
        1 for k, v in key.items()
        if exercise_2_answers.get(k, "").strip().lower() == v
    )
    return correct, len(key)


def score_exercise_3():
    key = {
        "scenario_one_off_failure": "should_not_trip",
        "scenario_threshold_hit": "should_trip",
        "scenario_below_threshold": "should_not_trip",
        "scenario_half_open_fails": "should_trip",
    }
    correct = sum(
        1 for k, v in key.items()
        if exercise_3_answers.get(k, "").strip().lower() == v
    )
    return correct, len(key)


def score_exercise_4():
    expected = exponential_backoff_delay(3, 0.25)
    correct = (
        exercise_4_delay_seconds is not None
        and abs(exercise_4_delay_seconds - expected) < 1e-9
    )
    return int(correct), 1


def score_exercise_5():
    expected = is_retryable("connection_reset")
    correct = exercise_5_is_retryable == expected
    return int(correct), 1


def score_exercise_6():
    expected = circuit_should_trip(4, 4)
    correct = exercise_6_should_trip == expected
    return int(correct), 1


def score_exercise_7():
    expected = decide_fallback(False, 45, 10, True)
    correct = exercise_7_fallback_decision == expected
    return int(correct), 1


def score_exercise_8():
    key = ["b", "a", "c", "d"]
    correct = 1 if [x.strip().lower() for x in exercise_8_order] == key else 0
    return correct, 1


def main():
    exercises = [
        ("Exercise 1 -- retryable-vs-not classification", score_exercise_1),
        ("Exercise 2 -- fallback-choice judgment", score_exercise_2),
        ("Exercise 3 -- circuit-breaker-trip judgment", score_exercise_3),
        ("Exercise 4 -- exponential backoff arithmetic", score_exercise_4),
        ("Exercise 5 -- retryable classification via function", score_exercise_5),
        ("Exercise 6 -- circuit-breaker threshold arithmetic", score_exercise_6),
        ("Exercise 7 -- fallback decision via function", score_exercise_7),
        ("Exercise 8 -- method ordering", score_exercise_8),
    ]

    total_correct = 0
    total_possible = 0
    print("Chapter 10 Exercises -- Score Report")
    print("=" * 60)
    for label, fn in exercises:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    if total_possible and total_correct == total_possible:
        print("Perfect score -- LedgerAssist's reliability logic is fully reasoned through.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
