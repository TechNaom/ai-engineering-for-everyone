"""
Chapter 4 Practice Bank: Structured Output and Tool-Calling Contracts

Eight short, independent scenarios, each its own fictional system --
none of them Gladstone Benefits/BenefitsBot (the lesson) or Thornbury
Travel/TripCraft (the exercises) again. Each scenario is a few sentences
and one judgment call about this chapter's discipline. The point isn't
depth on one system (that's what the exercises did) -- it's speed and
accuracy across many different systems, the way a real contract review
actually feels.

Fill in each TODO, then run:

    python3 starter.py

to see your score. Compare against solution.py for reference answers.
"""

# ---------------------------------------------------------------------------
# Scenario 1 -- Cattleman's Ridge Veterinary Supply (strict mode)
# Cattleman's Ridge's ordering assistant has a tool schema whose top-level
# parameters object leaves additionalProperties unset (so extra,
# unlisted fields are silently allowed through). Per this chapter's
# strict-mode discipline, is this schema strict-mode compliant?
# Answer "yes" or "no".
# ---------------------------------------------------------------------------
scenario_1_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 2 -- Ashgrove Property Management (validate before use)
# Ashgrove's maintenance-request tool checks that a returned unit_id is
# schema-valid (a string), then immediately writes it to the work-order
# system, without checking whether that unit_id actually exists in
# Ashgrove's property database. Per this chapter's two-layer validation
# discussion, is skipping that existence check a real gap? Answer "yes"
# or "no".
# ---------------------------------------------------------------------------
scenario_2_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 3 -- Pinnacle Fitness Studios (malformed-response classification)
# Pinnacle's class-booking assistant returns:
#   {"member_id": "M55", "class_type": "yoga", "session_time": "25:00"}
# This is valid JSON and has the right fields and types (all strings),
# but "25:00" isn't a real time of day the booking system can use. Which
# category does this fall under: "parse_error", "schema_violation",
# "semantic_error", or "refusal_or_empty"? Answer with the category name.
# ---------------------------------------------------------------------------
scenario_3_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 4 -- Redshaw Auto Parts (contract versioning)
# An engineer at Redshaw wants to change a tool schema's "part_category"
# enum from 5 allowed values to 6, updating both the model-facing tool
# definition and the warehouse system's own validator in the same
# change. Per this chapter's discipline, does this require a new, named
# contract version? Answer "yes" or "no".
# ---------------------------------------------------------------------------
scenario_4_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 5 -- Judgment -- Colby Creek Software
# A team says: "our tool calls are already strict-mode schema-valid
# every time, so we don't need any additional validation on our side."
# Per this chapter's discussion of schema validity versus correctness,
# is that reasoning sound? Answer "yes" or "no".
# ---------------------------------------------------------------------------
scenario_5_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 6 -- Judgment -- Fenwick Legal Services
# A team argues: "malformed tool-call output happens so rarely for us
# that it's not worth building a retry-with-feedback path -- we'll just
# let it fail and have someone notice later." Per this chapter's
# malformed-output guidance, is skipping a bounded retry-and-fallback
# path a sound decision? Answer "yes" or "no".
# ---------------------------------------------------------------------------
scenario_6_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 7 (production-gear) -- Openfield Agriculture Co-op
# Openfield's supply-order tool has an 8-second total latency budget for
# a tool-call round trip. Each model call (first attempt or retry) takes
# 2 seconds. 2 seconds are reserved for the final response after a valid
# result is obtained. Compute the MAXIMUM number of retry attempts (not
# counting the first attempt) that fit in the remaining budget.
# ---------------------------------------------------------------------------
scenario_7_answer = None  # TODO: int

# ---------------------------------------------------------------------------
# Scenario 8 (production-gear) -- Twin Rivers Grain Cooperative
# Twin Rivers' delivery-scheduling tool schema has a top-level parameters
# object with 7 total properties. For the schema to be strict-mode
# compliant, how many of those 7 properties must appear in the
# "required" array (counting a nullable-typed optional field as
# satisfying this)?
# ---------------------------------------------------------------------------
scenario_8_answer = None  # TODO: int


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def score():
    results = []
    results.append(("Scenario 1 (Cattleman's Ridge Veterinary Supply)", scenario_1_answer.strip().lower() == "no", 1))
    results.append(("Scenario 2 (Ashgrove Property Management)", scenario_2_answer.strip().lower() == "yes", 1))
    results.append(("Scenario 3 (Pinnacle Fitness Studios)", scenario_3_answer.strip().lower() == "semantic_error", 1))
    results.append(("Scenario 4 (Redshaw Auto Parts)", scenario_4_answer.strip().lower() == "yes", 1))
    results.append(("Scenario 5 (Colby Creek Software, judgment)", scenario_5_answer.strip().lower() == "no", 1))
    results.append(("Scenario 6 (Fenwick Legal Services, judgment)", scenario_6_answer.strip().lower() == "no", 1))
    results.append(("Scenario 7 (Openfield Agriculture Co-op)", scenario_7_answer == 2, 1))
    results.append(("Scenario 8 (Twin Rivers Grain Cooperative)", scenario_8_answer == 7, 1))
    return results


def main():
    print("Chapter 4 Practice Bank -- Score Report")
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
