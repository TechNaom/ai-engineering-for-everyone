"""
Chapter 4 Exercises: Structured Output and Tool-Calling Contracts

Scenario for these exercises (deliberately different from the lesson's
Gladstone Benefits/BenefitsBot hook, so you apply the discipline fresh,
not just recall the lesson's answers):

    Thornbury Travel is a fictional corporate travel-booking company.
    Its "TripCraft" assistant helps employees book flights by calling a
    book_flight tool/function against Thornbury's booking API. The tool
    takes employee_id, origin, destination, departure_date, and
    cabin_class (an enum: economy, premium_economy, business, first).
    Nobody has ever audited TripCraft's contract for strict-mode
    compliance, validated a response before using it, or thought about
    what happens when a response is malformed. That's the discipline
    these exercises apply, step by step.

Fill in every TODO below, then run this file:

    python3 starter.py

to see your score. Compare against solution.py for reference answers.
"""

CABIN_CLASSES = ["economy", "premium_economy", "business", "first"]

# ---------------------------------------------------------------------------
# Exercise 1 -- Strict-mode audit. For each proposed field definition,
# decide whether it is strict-mode compliant ("compliant") or not
# ("non_compliant"), per this chapter's strict-mode rules (every object
# sets additionalProperties: false; every field is in "required" or
# modeled as an explicit nullable type).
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

# TODO 1: fill in "compliant" or "non_compliant" for each field above.
exercise_1_answers = {
    "field_a": "",  # TODO
    "field_b": "",  # TODO
    "field_c": "",  # TODO
    "field_d": "",  # TODO
}

# ---------------------------------------------------------------------------
# Exercise 2 -- Validation-layer classification. For each check below,
# decide whether it belongs in SCHEMA validation (type/shape/enum
# membership, enforceable by a JSON schema) or BUSINESS_RULE validation
# (a cross-field or cross-system fact a schema can't express). Answer
# "schema" or "business_rule".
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

# TODO 2: fill in "schema" or "business_rule" for each check above.
exercise_2_answers = {
    "check_departure_date_is_string": "",              # TODO
    "check_cabin_class_matches_fare_availability": "",  # TODO
    "check_cabin_class_enum_membership": "",            # TODO
    "check_departure_before_return": "",                # TODO
}

# ---------------------------------------------------------------------------
# Exercise 3 -- Malformed-response classification. Classify each response
# below into exactly one category: "parse_error" (not valid JSON at all),
# "schema_violation" (valid JSON, but violates the schema), "semantic_error"
# (schema-valid, but wrong per a business rule), or "refusal_or_empty"
# (the model declined or returned nothing usable).
# ---------------------------------------------------------------------------
EXERCISE_3_RESPONSES = {
    "response_a": 'Sure! I\'d book that for you: {"origin": "SFO"...',  # trailing text, unparseable JSON
    "response_b": '{"employee_id": "E101", "origin": "SFO", "destination": "JFK", "departure_date": "2026-09-01", "cabin_class": "luxury"}',  # "luxury" not in enum
    "response_c": '{"employee_id": "E101", "origin": "SFO", "destination": "JFK", "departure_date": "2019-01-01", "cabin_class": "economy"}',  # valid shape, but a date years in the past
    "response_d": "I'm not able to help with that request.",
}

# TODO 3: fill in the category for each response above.
exercise_3_answers = {
    "response_a": "",  # TODO
    "response_b": "",  # TODO
    "response_c": "",  # TODO
    "response_d": "",  # TODO
}

# ---------------------------------------------------------------------------
# Exercise 4 (production-gear) -- Retry-budget arithmetic. TripCraft's
# booking endpoint has a hard 6-second total latency budget for the whole
# tool-call round trip. Each model call (including a retry) takes 1.5
# seconds, and each schema validation check takes negligible time. The
# system reserves 1.5 seconds for the final response after a valid
# result is obtained. Compute the MAXIMUM number of retry attempts
# (not counting the first attempt) that fit in the remaining budget.
# ---------------------------------------------------------------------------
exercise_4_max_retries = None  # TODO: int

# ---------------------------------------------------------------------------
# Exercise 5 (production-gear) -- Contract-versioning decision. For each
# proposed action, decide whether it requires a new, named contract
# version (True) or not (False).
# ---------------------------------------------------------------------------
EXERCISE_5_ACTIONS = {
    "add_first_class_enum_value": "Adding 'first' as a new allowed cabin_class enum value, updated in both the tool schema and the booking API's validator.",
    "read_current_schema_to_debug": "Reading the current schema's JSON to understand why a booking failed, without changing anything.",
    "loosen_additionalProperties_to_true": "Changing the top-level parameters object's additionalProperties from false to true 'to be more flexible'.",
    "roll_back_to_last_weeks_schema": "Reverting the schema to exactly what it required last week, before this week's edit.",
}

# TODO 5: fill in True (requires a new named version) or False (does not)
# for each action above.
exercise_5_answers = {
    "add_first_class_enum_value": None,          # TODO
    "read_current_schema_to_debug": None,         # TODO
    "loosen_additionalProperties_to_true": None,  # TODO
    "roll_back_to_last_weeks_schema": None,       # TODO
}

# ---------------------------------------------------------------------------
# Exercise 6 (production-gear) -- Validate-before-use judgment. For each
# dispatcher step below, decide whether it should happen BEFORE the tool
# handler executes (True) or is only meaningful AFTER execution (False).
# ---------------------------------------------------------------------------
EXERCISE_6_STEPS = {
    "check_tool_name_is_allowed": "Confirm the tool name matches one of the allowed tools.",
    "validate_arguments_against_schema": "Validate the arguments against the tool's JSON schema.",
    "log_the_final_booking_confirmation_number": "Log the confirmation number the booking API returned.",
    "check_business_rule_fare_availability": "Confirm the requested cabin_class is actually on sale for this flight.",
    "return_tool_result_to_model": "Send the tool's result back to the model as a tool_result block.",
}

# TODO 6: fill in True (belongs before execution) or False (only
# meaningful after execution) for each step above.
exercise_6_answers = {
    "check_tool_name_is_allowed": None,               # TODO
    "validate_arguments_against_schema": None,        # TODO
    "log_the_final_booking_confirmation_number": None, # TODO
    "check_business_rule_fare_availability": None,     # TODO
    "return_tool_result_to_model": None,                # TODO
}

# ---------------------------------------------------------------------------
# Exercise 7 (production-gear) -- Method ordering. Chapter 4's
# contract-design workflow has six ordered steps. Given the four steps
# below out of order, put them back in the chapter's correct order
# (write the letters as a list, e.g. ["b", "a", "d", "c"]).
#   a. Add a business-rule validation layer for anything a type system
#      can't express.
#   b. Design the schema in strict mode from the start.
#   c. Name every real consumer of the schema, not just the model-facing
#      side.
#   d. Validate on your own side, independently of provider enforcement.
# ---------------------------------------------------------------------------
exercise_7_order = []  # TODO: list of 4 letters in the correct order

# ---------------------------------------------------------------------------
# Exercise 8 (production-gear) -- Safeguard completeness check. Before a
# TripCraft contract change is considered safe to ship, confirm every
# required safeguard was completed. Fill in exercise_8_completed with
# all 5 keys from REQUIRED_SAFEGUARDS below.
# ---------------------------------------------------------------------------
REQUIRED_SAFEGUARDS = {
    "strict_mode_schema",
    "independent_revalidation",
    "business_rule_layer",
    "bounded_retry_with_fallback",
    "versioned_across_all_consumers",
}

exercise_8_completed = set()  # TODO: add all 5 safeguard names


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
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
    # Budget 6s. Reserve 1.5s for final response after a valid result.
    # Remaining for model calls: 4.5s. First attempt costs 1.5s, leaving
    # 3.0s, which fits 2 more calls at 1.5s each -> 2 retries max.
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
    print("Chapter 4 Exercises -- Score Report")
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
