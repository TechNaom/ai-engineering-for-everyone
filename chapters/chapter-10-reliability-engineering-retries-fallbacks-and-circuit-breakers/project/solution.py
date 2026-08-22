"""
Chapter 10 Project: Design Corrigan Steelworks' Reliability Controls for LineWatch

See README.md for the full scenario. Fill in every TODO below, then run:

    python3 starter.py

to see a structural self-check. This checks completeness and the facts
about LineWatch's fixture data and incident history that have one
objectively correct answer (the same way Chapter 9's project checked its
latency arithmetic and incident classifications) -- it does not grade the
open-ended reasoning prose in Parts 1 and 4. Compare your full response
against solution.py, then self-grade against RUBRIC.md.
"""

# ---------------------------------------------------------------------------
# Part 1 -- Reliability-design plan. LineWatch has three components. For
# each, choose a treatment_type ("circuit_breaker_and_fallback",
# "retry_with_backoff", or "fail_fast_no_retry") and give a real reason
# (20+ characters) naming what makes that component the kind of component
# it is.
# ---------------------------------------------------------------------------
LINEWATCH_COMPONENTS = {
    "realtime_anomaly_alert": "Called by every one of Corrigan's ~25 concurrent line-monitoring stations whenever a sensor anomaly is detected, while a shift supervisor waits to decide whether to halt the line. High concurrency (many stations calling the same dependency at once) and high stakes (a wrong or missing alert is a real safety risk).",
    "daily_shift_summary_report": "A single nightly job, one caller, that summarizes the day's line activity for a shift supervisor to read the next morning. No live user waiting, and if tonight's run fails, tomorrow night's run covers the same ground -- genuinely deadline-tolerant.",
    "malformed_sensor_payload_ingestion": "A firmware bug on one sensor line intermittently sends a payload shape the ingestion API rejects with a real, deterministic 400 -- the exact same malformed payload will fail identically on every attempt until the firmware itself is fixed.",
}

# TODO 1: fill in treatment_type and reasoning for each component.
reliability_design_plan = {
    "realtime_anomaly_alert": {
        "treatment_type": "circuit_breaker_and_fallback",
        "reasoning": "Roughly 25 concurrent stations call the same dependency, so a degradation risks a retry storm across all of them at once; a circuit breaker gives shared, cross-caller awareness that stops every station from hammering an unhealthy provider, and a clear-failure fallback is required because a wrong or stale safety alert is a real hazard.",
    },
    "daily_shift_summary_report": {
        "treatment_type": "retry_with_backoff",
        "reasoning": "A single nightly caller with no concurrent-caller pile-on risk, and genuinely deadline-tolerant -- if every retry is exhausted tonight, tomorrow night's run covers the same ground, so backoff-protected retries are enough without a circuit breaker or a special fallback path.",
    },
    "malformed_sensor_payload_ingestion": {
        "treatment_type": "fail_fast_no_retry",
        "reasoning": "The malformed payload is a deterministic failure caused by a firmware bug -- the identical request will return the identical 400 on every attempt until the firmware itself is fixed, so retrying wastes cost and time and the correct move is to fail fast and log it for the firmware team.",
    },
}

# ---------------------------------------------------------------------------
# Part 2 -- Reliability computation. Use exponential_backoff_delay() and
# circuit_should_trip() (both already implemented) to compute two real
# numbers for the realtime_anomaly_alert component: the delay before its
# 3rd retry attempt (base_delay=0.2 seconds), and whether its circuit
# breaker (failure_threshold=4) should trip after 4 consecutive failures.
# ---------------------------------------------------------------------------
def exponential_backoff_delay(attempt, base_delay):
    return base_delay * (2 ** (attempt - 1))


def circuit_should_trip(consecutive_failures, failure_threshold):
    return consecutive_failures >= failure_threshold


# TODO 2a: call exponential_backoff_delay(3, 0.2). Assign the result.
anomaly_alert_3rd_retry_delay = exponential_backoff_delay(3, 0.2)

# TODO 2b: call circuit_should_trip(4, 4). Assign the result.
anomaly_alert_circuit_should_trip = circuit_should_trip(4, 4)

# TODO 2c: a real, descriptive finding (20+ characters) explaining what
# the two numbers mean for the realtime_anomaly_alert component
# specifically -- why it needs both a real backoff delay AND a circuit
# breaker, not just one or the other.
reliability_finding = (
    "The 0.8-second 3rd-retry delay gives a struggling provider real room to "
    "recover between attempts from one station, but with ~25 stations each "
    "retrying independently, backoff alone doesn't stop the combined load from "
    "compounding -- the circuit breaker tripping at 4 consecutive failures is "
    "what actually stops all 25 stations from continuing to call a provider "
    "that's already shown it's unhealthy."
)

# ---------------------------------------------------------------------------
# Part 3 -- Fallback decision. Use decide_fallback() (already implemented)
# to determine realtime_anomaly_alert's correct fallback: no secondary
# model is configured (secondary_model_available=False), the only cached
# alert for this exact sensor is 20 minutes old
# (cached_response_age_minutes=20), the staleness tolerance for a safety
# alert is 5 minutes (staleness_tolerance_minutes=5), and real-time
# accuracy is required (requires_real_time_accuracy=True) because a wrong
# or stale safety alert is a real hazard.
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


# TODO 3: assign the fallback decision string for realtime_anomaly_alert.
anomaly_alert_fallback_decision = decide_fallback(False, 20, 5, True)

# ---------------------------------------------------------------------------
# Part 4 -- Circuit-breaker-investment judgment. daily_shift_summary_report
# is a single-caller, deadline-tolerant nightly job (confirmed in Part 1).
# Given that, is adding a shared circuit breaker to THIS specific
# component actually a good use of engineering time? Answer True (yes,
# add one) or False (no, a circuit breaker's core value doesn't apply
# here), and give a real reason (20+ characters).
# ---------------------------------------------------------------------------
should_add_circuit_breaker_to_shift_summary = False
shift_summary_circuit_breaker_reasoning = (
    "A circuit breaker's core value is giving many independent, concurrent "
    "callers shared awareness that a dependency is unhealthy -- this report "
    "has exactly one caller (one nightly job), so there's no pile-on risk a "
    "breaker would prevent, and the job's own deadline tolerance (retry "
    "tomorrow) already covers what a breaker would add."
)

# ---------------------------------------------------------------------------
# Part 5 -- Incident classification. Classify each of LineWatch's real
# historical incidents below as one of: "retry_correctly_applied",
# "circuit_breaker_correctly_applied", "retry_storm_from_missing_backoff",
# or "fallback_silently_presented_as_primary".
# ---------------------------------------------------------------------------
INCIDENTS = {
    "incident_1": "Engineering added exponential backoff with jitter to the anomaly-alert component's transient-timeout retry loop. Failed calls now typically succeed on the 2nd or 3rd attempt, without adding meaningful extra load to the provider.",
    "incident_2": "A circuit breaker shared across all 25 line-monitoring stations tripped during a real, brief provider degradation. All 25 stations immediately stopped calling the provider for the cooldown window instead of each one independently retrying into the same ongoing degradation.",
    "incident_3": "A different, not-yet-updated component still retries every failure immediately, with zero delay between attempts. During a brief provider slowdown, those immediate, uncoordinated retries added enough extra load to turn a minor few-minute slowdown into a much longer, multi-minute outage.",
    "incident_4": "When the primary model failed, LineWatch quietly returned a secondary model's lower-confidence answer without labeling it as anything other than a normal, primary response. A supervisor treated the unlabeled summary as full-confidence, because nothing in the response disclosed that a fallback had fired.",
}

# TODO 5: classify each incident above.
incident_classifications = {
    "incident_1": "retry_correctly_applied",
    "incident_2": "circuit_breaker_correctly_applied",
    "incident_3": "retry_storm_from_missing_backoff",
    "incident_4": "fallback_silently_presented_as_primary",
}


# ===========================================================================
# Structural self-check -- do not need to edit anything below this line.
# ===========================================================================

VALID_TREATMENT_TYPES = {"circuit_breaker_and_fallback", "retry_with_backoff", "fail_fast_no_retry"}
CORRECT_TREATMENT_TYPES = {
    "realtime_anomaly_alert": "circuit_breaker_and_fallback",
    "daily_shift_summary_report": "retry_with_backoff",
    "malformed_sensor_payload_ingestion": "fail_fast_no_retry",
}

VALID_INCIDENT_TYPES = {
    "retry_correctly_applied", "circuit_breaker_correctly_applied",
    "retry_storm_from_missing_backoff", "fallback_silently_presented_as_primary",
}
CORRECT_INCIDENT_ANSWERS = {
    "incident_1": "retry_correctly_applied",
    "incident_2": "circuit_breaker_correctly_applied",
    "incident_3": "retry_storm_from_missing_backoff",
    "incident_4": "fallback_silently_presented_as_primary",
}


def check():
    checks = []

    plan_complete = all(
        reliability_design_plan.get(c, {}).get("treatment_type") in VALID_TREATMENT_TYPES
        and len(str(reliability_design_plan.get(c, {}).get("reasoning", "")).strip()) >= 20
        for c in LINEWATCH_COMPONENTS
    )
    checks.append((
        "All 3 components have a valid treatment_type and real reasoning (20+ chars)",
        plan_complete,
    ))
    plan_correct = all(
        reliability_design_plan.get(c, {}).get("treatment_type") == v
        for c, v in CORRECT_TREATMENT_TYPES.items()
    )
    checks.append((
        "All 3 treatment types correctly assigned (architecture check)",
        plan_correct,
    ))

    expected_delay = exponential_backoff_delay(3, 0.2)
    checks.append((
        "anomaly_alert_3rd_retry_delay correctly computed",
        anomaly_alert_3rd_retry_delay is not None
        and abs(anomaly_alert_3rd_retry_delay - expected_delay) < 1e-9,
    ))
    expected_trip = circuit_should_trip(4, 4)
    checks.append((
        "anomaly_alert_circuit_should_trip correctly computed",
        anomaly_alert_circuit_should_trip == expected_trip,
    ))
    checks.append((
        "reliability_finding is a real, descriptive note (20+ chars), not a placeholder",
        len(reliability_finding.strip()) >= 20,
    ))

    expected_fallback = decide_fallback(False, 20, 5, True)
    checks.append((
        "anomaly_alert_fallback_decision correctly computed",
        anomaly_alert_fallback_decision == expected_fallback,
    ))

    checks.append((
        "should_add_circuit_breaker_to_shift_summary is correctly False for this single-caller, deadline-tolerant job",
        should_add_circuit_breaker_to_shift_summary is False,
    ))
    checks.append((
        "shift_summary_circuit_breaker_reasoning is a real, descriptive note (20+ chars), not a placeholder",
        len(shift_summary_circuit_breaker_reasoning.strip()) >= 20,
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
    print("LineWatch Reliability-Engineering Design -- Structural Self-Check")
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
