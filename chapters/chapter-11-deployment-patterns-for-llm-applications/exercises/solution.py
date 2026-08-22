"""
Chapter 11 Exercises: Deployment Patterns for LLM Applications

Scenario for these exercises (deliberately different from the lesson's
Hartwell Sports Media/RecapCast hook, so you apply the discipline fresh,
not just recall the lesson's answers):

    Cobblestone Grocers is a fictional regional grocery chain. Its tool
    "AisleAssist" drafts weekly promo shelf-tag copy and short in-app
    deal descriptions from a merchandising feed. Engineering is
    retrofitting AisleAssist's deploy process with real shadow, canary,
    rollback, and config-vs-code discipline after a near-miss where a
    promo-copy change almost shipped to every store at once with no
    observation window at all.

Fill in every TODO below, then run this file:

    python3 starter.py

to see your score. Compare against solution.py for reference answers.
"""

# ---------------------------------------------------------------------------
# Exercise 1 -- Deployment-stage judgment. For each scenario below, decide
# which stage this chapter's discipline argues for next: "shadow" (observe
# against real traffic, serve nothing), "canary" (serve a small real
# slice), or "full_rollout" (serve everyone).
# ---------------------------------------------------------------------------
EXERCISE_1_SCENARIOS = {
    "scenario_brand_new_template": "A completely rewritten promo-copy template has never run against real merchandising data at all -- its behavior on real, messy real-world product names is still unknown.",
    "scenario_shadow_clean_two_weeks": "A candidate template has run in shadow against two weeks of real traffic with zero mismatches against the current template's output, and a small-scale real-user test is the next open question (does the new phrasing actually read better to real shoppers).",
    "scenario_canary_clean_at_full_sample": "A canary running at 20% of stores has cleared its full required sample size with an error rate matching baseline and no latency regression, for a full week.",
    "scenario_one_word_typo_fix": "A single-character typo fix to one shelf-tag string (correcting 'recieve' to 'receive'), already reviewed, with no behavior or formatting change of any kind.",
}

# TODO 1: fill in "shadow", "canary", or "full_rollout" for each scenario.
exercise_1_answers = {
    "scenario_brand_new_template": "shadow",
    "scenario_shadow_clean_two_weeks": "canary",
    "scenario_canary_clean_at_full_sample": "full_rollout",
    "scenario_one_word_typo_fix": "full_rollout",
}

# ---------------------------------------------------------------------------
# Exercise 2 -- Promotion/rollback decision judgment. For each scenario
# below, decide "promote", "hold", or "rollback" per this chapter's canary
# discipline.
# ---------------------------------------------------------------------------
EXERCISE_2_SCENARIOS = {
    "scenario_underpowered": "The canary has served only 40 of the required 300-request minimum sample so far. Its error rate looks fine at this size.",
    "scenario_clean": "The canary has cleared its full required sample. Error rate matches baseline exactly, and latency is within 5% of baseline.",
    "scenario_error_spike": "The canary has cleared its full required sample. Its error rate is four times the known-good baseline -- well past the 2x rollback ceiling.",
    "scenario_borderline": "The canary has cleared its full required sample. Error rate is slightly above baseline but under the rollback ceiling, and latency is a little over the promote bar but under the rollback ceiling too.",
}

# TODO 2: fill in "promote", "hold", or "rollback" for each scenario.
exercise_2_answers = {
    "scenario_underpowered": "hold",
    "scenario_clean": "promote",
    "scenario_error_spike": "rollback",
    "scenario_borderline": "hold",
}

# ---------------------------------------------------------------------------
# Exercise 3 -- Rollback-restorability judgment. For each scenario below,
# decide "cleanly_restorable" (a revert alone restores everything the
# change touched) or "not_cleanly_restorable" (a revert alone leaves some
# real state unrestored).
# ---------------------------------------------------------------------------
EXERCISE_3_SCENARIOS = {
    "scenario_prompt_only_file": "The change touched only a dedicated promo-copy-template file, with no other config or routing logic living in that same file.",
    "scenario_bundled_routing": "The change touched a shared config file that holds both the promo-copy template text AND the store-to-template routing map, and the routing map's previous values were overwritten rather than versioned.",
    "scenario_model_version_pointer": "The change touched only a model-version pointer value in a dedicated config file; the previous model version is still deployed and reachable.",
    "scenario_already_sent_push_notification": "The change caused an incorrect promo push notification to be sent to shoppers' phones before the error was caught.",
}

# TODO 3: fill in "cleanly_restorable" or "not_cleanly_restorable" for each scenario.
exercise_3_answers = {
    "scenario_prompt_only_file": "cleanly_restorable",
    "scenario_bundled_routing": "not_cleanly_restorable",
    "scenario_model_version_pointer": "cleanly_restorable",
    "scenario_already_sent_push_notification": "not_cleanly_restorable",
}

# ---------------------------------------------------------------------------
# Exercise 4 (production-gear) -- Canary decision arithmetic. Use
# canary_decision() below (already implemented) to decide the outcome for
# AisleAssist's canary: sample_size=500, min_sample_size=300, error_count=6,
# baseline_error_rate=0.01, canary_p95_ms=520, baseline_p95_ms=500.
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


# TODO 4: call canary_decision() with the parameters described above and
# assign the result.
exercise_4_decision = canary_decision(500, 300, 6, 0.01, 520, 500)

# ---------------------------------------------------------------------------
# Exercise 5 (production-gear) -- Rollback trigger via function. Use
# rollback_should_trigger() below (already implemented) to decide whether
# a latency_regression signal of magnitude 1.5 against a threshold of 1.3
# should trigger a rollback.
# ---------------------------------------------------------------------------
def rollback_should_trigger(signal_kind, magnitude, threshold):
    if signal_kind == "manual_override":
        return True
    if signal_kind in {"error_rate_spike", "latency_regression"}:
        return magnitude >= threshold
    raise ValueError(f"unrecognized rollback signal kind: {signal_kind}")


# TODO 5: call rollback_should_trigger() with the parameters described
# above and assign the result.
exercise_5_should_rollback = rollback_should_trigger("latency_regression", 1.5, 1.3)

# ---------------------------------------------------------------------------
# Exercise 6 (production-gear) -- Config-vs-code classification via
# function. Use is_config_deployable() below (already implemented) to
# classify a "feature_flag_percentage" change.
# ---------------------------------------------------------------------------
def is_config_deployable(change_kind):
    CONFIG_ONLY = {"prompt_text_edit", "model_version_pointer", "threshold_value",
                    "feature_flag_percentage", "routing_weight"}
    CODE_REQUIRED = {"new_tool_schema", "new_dispatcher_logic", "new_endpoint",
                      "dependency_upgrade"}
    if change_kind in CONFIG_ONLY:
        return "config_deploy"
    if change_kind in CODE_REQUIRED:
        return "code_deploy"
    raise ValueError(f"unclassified change kind: {change_kind}")


# TODO 6: call is_config_deployable() with "feature_flag_percentage" and
# assign the result.
exercise_6_classification = is_config_deployable("feature_flag_percentage")

# ---------------------------------------------------------------------------
# Exercise 7 (production-gear) -- Canary slice-size arithmetic. Use
# canary_slice_size() below (already implemented) to compute how many of
# AisleAssist's 1,200 daily requests a 15% canary slice receives.
# ---------------------------------------------------------------------------
def canary_slice_size(total_requests, percentage):
    """percentage is a whole number, e.g. 15 for 15%."""
    return round(total_requests * (percentage / 100))


# TODO 7: call canary_slice_size() with total_requests=1200, percentage=15,
# and assign the result.
exercise_7_slice_size = canary_slice_size(1200, 15)

# ---------------------------------------------------------------------------
# Exercise 8 (production-gear) -- Method ordering. Given the four steps
# below out of order, put them back in this chapter's correct order (write
# the letters as a list, e.g. ["b", "a", "d", "c"]).
#   a. Canary the change to a small, real slice, with a stated decision
#      rule.
#   b. Shadow the change against real traffic before it's ever
#      user-facing.
#   c. Define the rollback trigger in advance, as a real signal.
#   d. Know exactly what a rollback restores, before you need it.
# ---------------------------------------------------------------------------
exercise_8_order = ["b", "a", "c", "d"]


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def score_exercise_1():
    key = {
        "scenario_brand_new_template": "shadow",
        "scenario_shadow_clean_two_weeks": "canary",
        "scenario_canary_clean_at_full_sample": "full_rollout",
        "scenario_one_word_typo_fix": "full_rollout",
    }
    correct = sum(
        1 for k, v in key.items()
        if exercise_1_answers.get(k, "").strip().lower() == v
    )
    return correct, len(key)


def score_exercise_2():
    key = {
        "scenario_underpowered": "hold",
        "scenario_clean": "promote",
        "scenario_error_spike": "rollback",
        "scenario_borderline": "hold",
    }
    correct = sum(
        1 for k, v in key.items()
        if exercise_2_answers.get(k, "").strip().lower() == v
    )
    return correct, len(key)


def score_exercise_3():
    key = {
        "scenario_prompt_only_file": "cleanly_restorable",
        "scenario_bundled_routing": "not_cleanly_restorable",
        "scenario_model_version_pointer": "cleanly_restorable",
        "scenario_already_sent_push_notification": "not_cleanly_restorable",
    }
    correct = sum(
        1 for k, v in key.items()
        if exercise_3_answers.get(k, "").strip().lower() == v
    )
    return correct, len(key)


def score_exercise_4():
    expected = canary_decision(500, 300, 6, 0.01, 520, 500)
    correct = exercise_4_decision == expected
    return int(correct), 1


def score_exercise_5():
    expected = rollback_should_trigger("latency_regression", 1.5, 1.3)
    correct = exercise_5_should_rollback == expected
    return int(correct), 1


def score_exercise_6():
    expected = is_config_deployable("feature_flag_percentage")
    correct = exercise_6_classification == expected
    return int(correct), 1


def score_exercise_7():
    expected = canary_slice_size(1200, 15)
    correct = exercise_7_slice_size == expected
    return int(correct), 1


def score_exercise_8():
    key = ["b", "a", "c", "d"]
    correct = 1 if [x.strip().lower() for x in exercise_8_order] == key else 0
    return correct, 1


def main():
    exercises = [
        ("Exercise 1 -- deployment-stage judgment", score_exercise_1),
        ("Exercise 2 -- promotion/rollback decision judgment", score_exercise_2),
        ("Exercise 3 -- rollback-restorability judgment", score_exercise_3),
        ("Exercise 4 -- canary decision arithmetic", score_exercise_4),
        ("Exercise 5 -- rollback trigger via function", score_exercise_5),
        ("Exercise 6 -- config-vs-code classification via function", score_exercise_6),
        ("Exercise 7 -- canary slice-size arithmetic", score_exercise_7),
        ("Exercise 8 -- method ordering", score_exercise_8),
    ]

    total_correct = 0
    total_possible = 0
    print("Chapter 11 Exercises -- Score Report")
    print("=" * 60)
    for label, fn in exercises:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    if total_possible and total_correct == total_possible:
        print("Perfect score -- AisleAssist's deployment logic is fully reasoned through.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
