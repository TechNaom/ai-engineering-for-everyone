"""
Chapter 4 Exercises: Structured Output and Tool-Calling Contracts -- REFERENCE SOLUTION

See starter.py for the full scenario description and instructions. This
file is the completed reference answer key -- run it directly to see a
perfect score.
"""

CABIN_CLASSES = ["economy", "premium_economy", "business", "first"]

# ---------------------------------------------------------------------------
# Exercise 1 -- Strict-mode audit.
# ---------------------------------------------------------------------------
EXERCISE_1_FIELDS = {
    "field_a": (
        'The top-level "parameters" object has properties employee_id, '
        'origin, destination, departure_date, cabin_class -- all four '
        'listed in "required", and additionalProperties is set to false.'
    ),
    "field_b": (
        'The top-level "parameters" object lists employee_id and origin '
        'in "required", but departure_date and cabin_class are omitted '
        'from "required" entirely (not modeled as nullable either). '
        'additionalProperties is set to false.'
    ),
    "field_c": (
        'The top-level "parameters" object has all four fields in '
        '"required", but additionalProperties is not set at all '
        '(defaults to allowing extra, unlisted fields).'
    ),
    "field_d": (
        'A "booking_reference" field is optional -- modeled as '
        '{"type": ["string", "null"]} and included in "required" (the '
        'strict-mode-correct way to model an optional field). '
        'additionalProperties is false.'
    ),
}

exercise_1_answers = {
    "field_a": "compliant",
    "field_b": "non_compliant",
    "field_c": "non_compliant",
    "field_d": "compliant",
}

# ---------------------------------------------------------------------------
# Exercise 2 -- Validation-layer classification.
# ---------------------------------------------------------------------------
EXERCISE_2_CHECKS = {
    "check_departure_date_is_string": "departure_date must be a string in date format.",
    "check_cabin_class_matches_fare_availability": (
        "cabin_class must be one that is actually on sale for this "
        "specific flight number and date, per the live fares system."
    ),
    "check_cabin_class_enum_membership": "cabin_class must be one of the 4 listed enum values.",
    "check_departure_before_return": (
        "For round-trip bookings, departure_date must be strictly "
        "before the separately-submitted return_date."
    ),
}

exercise_2_answers = {
    "check_departure_date_is_string": "schema",
    "check_cabin_class_matches_fare_availability": "business_rule",
    "check_cabin_class_enum_membership": "schema",
    "check_departure_before_return": "business_rule",
}

# ---------------------------------------------------------------------------
# Exercise 3 -- Malformed-response classification.
# ---------------------------------------------------------------------------
EXERCISE_3_RESPONSES = {
    "response_a": 'Sure! I\'d book that for you: {"origin": "SFO"...',
    "response_b": '{"employee_id": "E101", "origin": "SFO", "destination": "JFK", "departure_date": "2026-09-01", "cabin_class": "luxury"}',
    "response_c": '{"employee_id": "E101", "origin": "SFO", "destination": "JFK", "departure_date": "2019-01-01", "cabin_class": "economy"}',
    "response_d": "I'm not able to help with that request.",
}

exercise_3_answers = {
    "response_a": "parse_error",
    "response_b": "schema_violation",
    "response_c": "semantic_error",
    "response_d": "refusal_or_empty",
}

# ---------------------------------------------------------------------------
# Exercise 4 (production-gear) -- Retry-budget arithmetic.
# Budget 6s total. Reserve 1.5s for the final response after a valid
# result is obtained -> 4.5s left for model calls. First attempt costs
# 1.5s, leaving 3.0s, which fits exactly 2 more 1.5s calls -> 2 retries.
# ---------------------------------------------------------------------------
exercise_4_max_retries = 2

# ---------------------------------------------------------------------------
# Exercise 5 (production-gear) -- Contract-versioning decision.
# ---------------------------------------------------------------------------
EXERCISE_5_ACTIONS = {
    "add_first_class_enum_value": "Adding 'first' as a new allowed cabin_class enum value, updated in both the tool schema and the booking API's validator.",
    "read_current_schema_to_debug": "Reading the current schema's JSON to understand why a booking failed, without changing anything.",
    "loosen_additionalProperties_to_true": "Changing the top-level parameters object's additionalProperties from false to true 'to be more flexible'.",
    "roll_back_to_last_weeks_schema": "Reverting the schema to exactly what it required last week, before this week's edit.",
}

exercise_5_answers = {
    "add_first_class_enum_value": True,
    "read_current_schema_to_debug": False,
    "loosen_additionalProperties_to_true": True,
    "roll_back_to_last_weeks_schema": True,
}

# ---------------------------------------------------------------------------
# Exercise 6 (production-gear) -- Validate-before-use judgment.
# ---------------------------------------------------------------------------
EXERCISE_6_STEPS = {
    "check_tool_name_is_allowed": "Confirm the tool name matches one of the allowed tools.",
    "validate_arguments_against_schema": "Validate the arguments against the tool's JSON schema.",
    "log_the_final_booking_confirmation_number": "Log the confirmation number the booking API returned.",
    "check_business_rule_fare_availability": "Confirm the requested cabin_class is actually on sale for this flight.",
    "return_tool_result_to_model": "Send the tool's result back to the model as a tool_result block.",
}

exercise_6_answers = {
    "check_tool_name_is_allowed": True,
    "validate_arguments_against_schema": True,
    "log_the_final_booking_confirmation_number": False,
    "check_business_rule_fare_availability": True,
    "return_tool_result_to_model": False,
}

# ---------------------------------------------------------------------------
# Exercise 7 (production-gear) -- Method ordering.
# ---------------------------------------------------------------------------
exercise_7_order = ["b", "c", "d", "a"]

# ---------------------------------------------------------------------------
# Exercise 8 (production-gear) -- Safeguard completeness check.
# ---------------------------------------------------------------------------
REQUIRED_SAFEGUARDS = {
    "strict_mode_schema",
    "independent_revalidation",
    "business_rule_layer",
    "bounded_retry_with_fallback",
    "versioned_across_all_consumers",
}

exercise_8_completed = set(REQUIRED_SAFEGUARDS)


# ===========================================================================
# Scoring harness -- identical to starter.py.
# ===========================================================================

def score_exercise_1():
    key = {
        "field_a": "compliant",
        "field_b": "non_compliant",
        "field_c": "non_compliant",
        "field_d": "compliant",
    }
    correct = sum(
        1 for k, v in key.items()
        if exercise_1_answers.get(k, "").strip().lower() == v
    )
    return correct, len(key)


def score_exercise_2():
    key = {
        "check_departure_date_is_string": "schema",
        "check_cabin_class_matches_fare_availability": "business_rule",
        "check_cabin_class_enum_membership": "schema",
        "check_departure_before_return": "business_rule",
    }
    correct = sum(
        1 for k, v in key.items()
        if exercise_2_answers.get(k, "").strip().lower() == v
    )
    return correct, len(key)


def score_exercise_3():
    key = {
        "response_a": "parse_error",
        "response_b": "schema_violation",
        "response_c": "semantic_error",
        "response_d": "refusal_or_empty",
    }
    correct = sum(
        1 for k, v in key.items()
        if exercise_3_answers.get(k, "").strip().lower() == v
    )
    return correct, len(key)


def score_exercise_4():
    expected = 2
    correct = 1 if exercise_4_max_retries == expected else 0
    return correct, 1


def score_exercise_5():
    key = {
        "add_first_class_enum_value": True,
        "read_current_schema_to_debug": False,
        "loosen_additionalProperties_to_true": True,
        "roll_back_to_last_weeks_schema": True,
    }
    correct = sum(1 for k, v in key.items() if exercise_5_answers.get(k) is v)
    return correct, len(key)


def score_exercise_6():
    key = {
        "check_tool_name_is_allowed": True,
        "validate_arguments_against_schema": True,
        "log_the_final_booking_confirmation_number": False,
        "check_business_rule_fare_availability": True,
        "return_tool_result_to_model": False,
    }
    correct = sum(1 for k, v in key.items() if exercise_6_answers.get(k) is v)
    return correct, len(key)


def score_exercise_7():
    key = ["b", "c", "d", "a"]
    correct = 1 if [x.strip().lower() for x in exercise_7_order] == key else 0
    return correct, 1


def score_exercise_8():
    correct = len(REQUIRED_SAFEGUARDS & exercise_8_completed)
    return correct, len(REQUIRED_SAFEGUARDS)


def main():
    exercises = [
        ("Exercise 1 -- strict-mode audit", score_exercise_1),
        ("Exercise 2 -- validation-layer classification", score_exercise_2),
        ("Exercise 3 -- malformed-response classification", score_exercise_3),
        ("Exercise 4 -- retry-budget arithmetic", score_exercise_4),
        ("Exercise 5 -- contract-versioning decision", score_exercise_5),
        ("Exercise 6 -- validate-before-use judgment", score_exercise_6),
        ("Exercise 7 -- method ordering", score_exercise_7),
        ("Exercise 8 -- safeguard completeness check", score_exercise_8),
    ]

    total_correct = 0
    total_possible = 0
    print("Chapter 4 Exercises -- Score Report (REFERENCE SOLUTION)")
    print("=" * 60)
    for label, fn in exercises:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    if total_possible and total_correct == total_possible:
        print("Perfect score -- TripCraft's contract discipline is fully reasoned through.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
