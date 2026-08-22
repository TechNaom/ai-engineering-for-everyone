"""
Chapter 5 Exercises: Building an Evaluation Harness -- REFERENCE SOLUTION

See starter.py for the full scenario description and instructions. This
file is the completed reference answer key -- run it directly to see a
perfect score.
"""

RIDER_LINE_CATEGORIES = ["missed_stop", "overcrowding", "safety_incident", "fare_dispute"]
RIDER_LINE_URGENCIES = ["low", "medium", "high"]

# ---------------------------------------------------------------------------
# Exercise 1 -- Golden-set coverage audit.
# ---------------------------------------------------------------------------
EXERCISE_1_CASES = {
    "case_a": "A tenth 'missed_stop, low urgency' case, identical in shape to nine existing cases covering that exact combination.",
    "case_b": "The first 'safety_incident, high urgency' case in the set -- this category/urgency combination has zero cases so far.",
    "case_c": "A case reproducing a real production failure from last month, where a fare_dispute ticket was misclassified as overcrowding.",
    "case_d": "Another 'overcrowding, medium urgency' case, worded differently but testing the identical scenario as three existing cases.",
}

exercise_1_answers = {
    "case_a": "redundant",
    "case_b": "good_addition",
    "case_c": "good_addition",
    "case_d": "redundant",
}

# ---------------------------------------------------------------------------
# Exercise 2 -- Scoring-method classification.
# ---------------------------------------------------------------------------
EXERCISE_2_CHECKS = {
    "check_category_exact_match": "The predicted category must exactly equal the golden label's category string.",
    "check_urgency_enum_membership": "The predicted urgency must be one of low/medium/high, matching the golden label.",
    "check_summary_reads_naturally": "The free-text summary should read as a natural, professional paraphrase of the rider's complaint -- there's no single correct wording.",
    "check_ticket_id_regex": r"The returned ticket_id must match the pattern ^RL-\d{5}$.",
}

exercise_2_answers = {
    "check_category_exact_match": "deterministic",
    "check_urgency_enum_membership": "deterministic",
    "check_summary_reads_naturally": "non_deterministic",
    "check_ticket_id_regex": "deterministic",
}

# ---------------------------------------------------------------------------
# Exercise 3 -- Smoke test vs. real eval classification.
# ---------------------------------------------------------------------------
EXERCISE_3_SCENARIOS = {
    "scenario_a": "3 canary tickets (one per major category) run automatically on every single commit, taking under 5 seconds.",
    "scenario_b": "The full 40-case golden set, covering every category/urgency combination, run before any prompt change reaches real riders.",
    "scenario_c": "A nightly run of all 40 golden-set cases plus a growing set of previously-found production failures.",
    "scenario_d": "2 hand-picked tickets checked by eye right before a demo to stakeholders.",
}

exercise_3_answers = {
    "scenario_a": "smoke_test",
    "scenario_b": "real_eval",
    "scenario_c": "real_eval",
    "scenario_d": "smoke_test",
}

# ---------------------------------------------------------------------------
# Exercise 4 (production-gear) -- Golden-set coverage arithmetic.
# 4 categories x 3 urgency levels = 12 minimum cases for full
# combinatorial coverage.
# ---------------------------------------------------------------------------
exercise_4_min_cases = 12

# ---------------------------------------------------------------------------
# Exercise 5 (production-gear) -- Golden-set versioning decision.
# ---------------------------------------------------------------------------
EXERCISE_5_ACTIONS = {
    "add_new_failure_case": "Adding a new case that reproduces a just-discovered production failure, with its own expected output.",
    "fix_typo_in_case_comment": "Fixing a typo in a code comment that describes an existing case, with no change to any input or expected output.",
    "remove_duplicate_case": "Removing a case that duplicates another case's exact scenario and expected output.",
    "reorder_cases_in_file": "Reordering the list of cases in the file for readability, with no change to any case's content.",
}

exercise_5_answers = {
    "add_new_failure_case": True,
    "fix_typo_in_case_comment": False,
    "remove_duplicate_case": True,
    "reorder_cases_in_file": False,
}

# ---------------------------------------------------------------------------
# Exercise 6 (production-gear) -- Runner-interface judgment.
# ---------------------------------------------------------------------------
EXERCISE_6_COMPONENTS = {
    "model_fn_interface": "The function that actually produces a prediction for a given case (a fixture, a transcript lookup, or a live API call).",
    "golden_set_cases": "The list of golden-set cases and their expected outputs.",
    "scoring_function": "The function that compares a prediction to a golden case's expected output.",
    "history_log_format": "The format used to persist each run's score with a version and timestamp.",
    "smoke_case_selection": "Which cases in the golden set are marked as smoke-test canaries.",
}

exercise_6_answers = {
    "model_fn_interface": True,
    "golden_set_cases": False,
    "scoring_function": False,
    "history_log_format": False,
    "smoke_case_selection": False,
}

# ---------------------------------------------------------------------------
# Exercise 7 (production-gear) -- Method ordering.
# ---------------------------------------------------------------------------
exercise_7_order = ["b", "a", "c", "d"]

# ---------------------------------------------------------------------------
# Exercise 8 (production-gear) -- Harness completeness check.
# ---------------------------------------------------------------------------
REQUIRED_COMPONENTS = {
    "versioned_golden_set",
    "deterministic_scoring_where_possible",
    "smoke_vs_eval_distinction",
    "swappable_model_interface",
    "persisted_run_history",
}

exercise_8_completed = set(REQUIRED_COMPONENTS)


# ===========================================================================
# Scoring harness -- identical to starter.py.
# ===========================================================================

def score_exercise_1():
    key = {
        "case_a": "redundant",
        "case_b": "good_addition",
        "case_c": "good_addition",
        "case_d": "redundant",
    }
    correct = sum(
        1 for k, v in key.items()
        if exercise_1_answers.get(k, "").strip().lower() == v
    )
    return correct, len(key)


def score_exercise_2():
    key = {
        "check_category_exact_match": "deterministic",
        "check_urgency_enum_membership": "deterministic",
        "check_summary_reads_naturally": "non_deterministic",
        "check_ticket_id_regex": "deterministic",
    }
    correct = sum(
        1 for k, v in key.items()
        if exercise_2_answers.get(k, "").strip().lower() == v
    )
    return correct, len(key)


def score_exercise_3():
    key = {
        "scenario_a": "smoke_test",
        "scenario_b": "real_eval",
        "scenario_c": "real_eval",
        "scenario_d": "smoke_test",
    }
    correct = sum(
        1 for k, v in key.items()
        if exercise_3_answers.get(k, "").strip().lower() == v
    )
    return correct, len(key)


def score_exercise_4():
    expected = len(RIDER_LINE_CATEGORIES) * len(RIDER_LINE_URGENCIES)
    correct = 1 if exercise_4_min_cases == expected else 0
    return correct, 1


def score_exercise_5():
    key = {
        "add_new_failure_case": True,
        "fix_typo_in_case_comment": False,
        "remove_duplicate_case": True,
        "reorder_cases_in_file": False,
    }
    correct = sum(1 for k, v in key.items() if exercise_5_answers.get(k) is v)
    return correct, len(key)


def score_exercise_6():
    key = {
        "model_fn_interface": True,
        "golden_set_cases": False,
        "scoring_function": False,
        "history_log_format": False,
        "smoke_case_selection": False,
    }
    correct = sum(1 for k, v in key.items() if exercise_6_answers.get(k) is v)
    return correct, len(key)


def score_exercise_7():
    key = ["b", "a", "c", "d"]
    correct = 1 if [x.strip().lower() for x in exercise_7_order] == key else 0
    return correct, 1


def score_exercise_8():
    correct = len(REQUIRED_COMPONENTS & exercise_8_completed)
    return correct, len(REQUIRED_COMPONENTS)


def main():
    exercises = [
        ("Exercise 1 -- golden-set coverage audit", score_exercise_1),
        ("Exercise 2 -- scoring-method classification", score_exercise_2),
        ("Exercise 3 -- smoke test vs. real eval classification", score_exercise_3),
        ("Exercise 4 -- golden-set coverage arithmetic", score_exercise_4),
        ("Exercise 5 -- golden-set versioning decision", score_exercise_5),
        ("Exercise 6 -- runner-interface judgment", score_exercise_6),
        ("Exercise 7 -- method ordering", score_exercise_7),
        ("Exercise 8 -- harness completeness check", score_exercise_8),
    ]

    total_correct = 0
    total_possible = 0
    print("Chapter 5 Exercises -- Score Report (REFERENCE SOLUTION)")
    print("=" * 60)
    for label, fn in exercises:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    if total_possible and total_correct == total_possible:
        print("Perfect score -- RiderLine's evaluation-harness discipline is fully reasoned through.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
