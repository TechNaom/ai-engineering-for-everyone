"""
Chapter 5 Exercises: Building an Evaluation Harness

Scenario for these exercises (deliberately different from the lesson's
Sable Ridge Insurance/ClaimScribe hook, so you apply the discipline
fresh, not just recall the lesson's answers):

    Copperfield Municipal Transit is a fictional city transit agency.
    Its internal tool "RiderLine" reads a rider's complaint ticket and
    classifies it by category (missed_stop, overcrowding,
    safety_incident, fare_dispute) and urgency (low, medium, high) for
    dispatch routing. Nobody has ever built a real golden-set evaluation
    harness for RiderLine -- prompt changes have shipped on a "looked
    fine on a couple tickets" basis. That's the discipline these
    exercises apply, step by step.

Fill in every TODO below, then run this file:

    python3 starter.py

to see your score. Compare against solution.py for reference answers.
"""

RIDER_LINE_CATEGORIES = ["missed_stop", "overcrowding", "safety_incident", "fare_dispute"]
RIDER_LINE_URGENCIES = ["low", "medium", "high"]

# ---------------------------------------------------------------------------
# Exercise 1 -- Golden-set coverage audit. For each proposed addition to
# RiderLine's golden set, decide whether it's a "good_addition" (adds real
# distribution coverage: a new category/urgency combo, or a real
# previously-found production failure) or "redundant" (duplicates
# coverage an existing case already provides).
# ---------------------------------------------------------------------------
EXERCISE_1_CASES = {
    "case_a": "A tenth 'missed_stop, low urgency' case, identical in shape to nine existing cases covering that exact combination.",
    "case_b": "The first 'safety_incident, high urgency' case in the set -- this category/urgency combination has zero cases so far.",
    "case_c": "A case reproducing a real production failure from last month, where a fare_dispute ticket was misclassified as overcrowding.",
    "case_d": "Another 'overcrowding, medium urgency' case, worded differently but testing the identical scenario as three existing cases.",
}

# TODO 1: fill in "good_addition" or "redundant" for each case above.
exercise_1_answers = {
    "case_a": "",  # TODO
    "case_b": "",  # TODO
    "case_c": "",  # TODO
    "case_d": "",  # TODO
}

# ---------------------------------------------------------------------------
# Exercise 2 -- Scoring-method classification. For each check below,
# decide whether it should be scored "deterministic" (exact match, enum
# membership, regex -- no ambiguity) or "non_deterministic" (a
# model-based judge is genuinely needed because there's no single
# correct form).
# ---------------------------------------------------------------------------
EXERCISE_2_CHECKS = {
    "check_category_exact_match": "The predicted category must exactly equal the golden label's category string.",
    "check_urgency_enum_membership": "The predicted urgency must be one of low/medium/high, matching the golden label.",
    "check_summary_reads_naturally": "The free-text summary should read as a natural, professional paraphrase of the rider's complaint -- there's no single correct wording.",
    "check_ticket_id_regex": r"The returned ticket_id must match the pattern ^RL-\d{5}$.",
}

# TODO 2: fill in "deterministic" or "non_deterministic" for each check.
exercise_2_answers = {
    "check_category_exact_match": "",     # TODO
    "check_urgency_enum_membership": "",  # TODO
    "check_summary_reads_naturally": "",  # TODO
    "check_ticket_id_regex": "",          # TODO
}

# ---------------------------------------------------------------------------
# Exercise 3 -- Smoke test vs. real eval classification. Classify each
# scenario below as "smoke_test" or "real_eval".
# ---------------------------------------------------------------------------
EXERCISE_3_SCENARIOS = {
    "scenario_a": "3 canary tickets (one per major category) run automatically on every single commit, taking under 5 seconds.",
    "scenario_b": "The full 40-case golden set, covering every category/urgency combination, run before any prompt change reaches real riders.",
    "scenario_c": "A nightly run of all 40 golden-set cases plus a growing set of previously-found production failures.",
    "scenario_d": "2 hand-picked tickets checked by eye right before a demo to stakeholders.",
}

# TODO 3: fill in "smoke_test" or "real_eval" for each scenario above.
exercise_3_answers = {
    "scenario_a": "",  # TODO
    "scenario_b": "",  # TODO
    "scenario_c": "",  # TODO
    "scenario_d": "",  # TODO
}

# ---------------------------------------------------------------------------
# Exercise 4 (production-gear) -- Golden-set coverage arithmetic.
# RiderLine has 4 categories and 3 urgency levels. For full combinatorial
# coverage (at least one golden-set case for every category/urgency
# combination), compute the MINIMUM number of golden-set cases needed.
# ---------------------------------------------------------------------------
exercise_4_min_cases = None  # TODO: int

# ---------------------------------------------------------------------------
# Exercise 5 (production-gear) -- Golden-set versioning decision. For
# each proposed action, decide whether it requires a new, named
# golden-set version (True) or not (False).
# ---------------------------------------------------------------------------
EXERCISE_5_ACTIONS = {
    "add_new_failure_case": "Adding a new case that reproduces a just-discovered production failure, with its own expected output.",
    "fix_typo_in_case_comment": "Fixing a typo in a code comment that describes an existing case, with no change to any input or expected output.",
    "remove_duplicate_case": "Removing a case that duplicates another case's exact scenario and expected output.",
    "reorder_cases_in_file": "Reordering the list of cases in the file for readability, with no change to any case's content.",
}

# TODO 5: fill in True (requires a new named version) or False (does not)
# for each action above.
exercise_5_answers = {
    "add_new_failure_case": None,     # TODO
    "fix_typo_in_case_comment": None, # TODO
    "remove_duplicate_case": None,    # TODO
    "reorder_cases_in_file": None,    # TODO
}

# ---------------------------------------------------------------------------
# Exercise 6 (production-gear) -- Runner-interface judgment. For each
# harness component below, decide whether it should CHANGE depending on
# which model_fn is plugged in (True -- it's part of the swappable model
# interface) or stay FIXED regardless of which model_fn is being tested
# (False -- it's shared infrastructure).
# ---------------------------------------------------------------------------
EXERCISE_6_COMPONENTS = {
    "model_fn_interface": "The function that actually produces a prediction for a given case (a fixture, a transcript lookup, or a live API call).",
    "golden_set_cases": "The list of golden-set cases and their expected outputs.",
    "scoring_function": "The function that compares a prediction to a golden case's expected output.",
    "history_log_format": "The format used to persist each run's score with a version and timestamp.",
    "smoke_case_selection": "Which cases in the golden set are marked as smoke-test canaries.",
}

# TODO 6: fill in True (changes with model_fn) or False (fixed
# infrastructure) for each component above.
exercise_6_answers = {
    "model_fn_interface": None,    # TODO
    "golden_set_cases": None,      # TODO
    "scoring_function": None,      # TODO
    "history_log_format": None,    # TODO
    "smoke_case_selection": None,  # TODO
}

# ---------------------------------------------------------------------------
# Exercise 7 (production-gear) -- Method ordering. Chapter 5's
# eval-harness build method has six ordered steps. Given the four steps
# below out of order, put them back in the chapter's correct order
# (write the letters as a list, e.g. ["b", "a", "d", "c"]).
#   a. Cover the actual case distribution, not just the easy path.
#   b. Curate a golden set from real traffic, not invented examples.
#   c. Score deterministically wherever the structure allows.
#   d. Separate a smoke test from a real eval, and run each for what
#      it's actually good for.
# ---------------------------------------------------------------------------
exercise_7_order = []  # TODO: list of 4 letters in the correct order

# ---------------------------------------------------------------------------
# Exercise 8 (production-gear) -- Harness completeness check. Before a
# RiderLine evaluation harness is considered a real harness (not just a
# spot check), confirm every required component was built. Fill in
# exercise_8_completed with all 5 keys from REQUIRED_COMPONENTS below.
# ---------------------------------------------------------------------------
REQUIRED_COMPONENTS = {
    "versioned_golden_set",
    "deterministic_scoring_where_possible",
    "smoke_vs_eval_distinction",
    "swappable_model_interface",
    "persisted_run_history",
}

exercise_8_completed = set()  # TODO: add all 5 component names


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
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
    expected = len(RIDER_LINE_CATEGORIES) * len(RIDER_LINE_URGENCIES)  # 4 * 3 = 12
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
    print("Chapter 5 Exercises -- Score Report")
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
