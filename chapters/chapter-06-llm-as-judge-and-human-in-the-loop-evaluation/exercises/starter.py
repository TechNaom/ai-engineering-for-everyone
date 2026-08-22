"""
Chapter 6 Exercises: LLM-as-Judge and Human-in-the-Loop Evaluation

Scenario for these exercises (deliberately different from the lesson's
Cascadeworks Software/TicketRecap hook, so you apply the discipline
fresh, not just recall the lesson's answers):

    Alderbrook Restaurant Group is a fictional multi-location restaurant
    company. Its internal tool "ReviewSense" reads a public online review
    and drafts a public response for a manager to approve and post. It
    classifies the review's rating_category (positive, neutral, negative)
    and drafts a response the manager can post as-is or edit. Nobody has
    calibrated a judge for the free-text response quality yet -- the team
    has been eyeballing drafts by hand. That's the discipline these
    exercises apply, step by step.

Fill in every TODO below, then run this file:

    python3 starter.py

to see your score. Compare against solution.py for reference answers.
"""

REVIEWSENSE_RATING_CATEGORIES = ["positive", "neutral", "negative"]

# ---------------------------------------------------------------------------
# Exercise 1 -- Scoring-method classification. For each check below,
# decide whether it should be scored "deterministic" (exact match, enum
# membership, length bound, required substring -- no ambiguity) or
# "non_deterministic" (a model-based judge is genuinely needed because
# there's no single correct form).
# ---------------------------------------------------------------------------
EXERCISE_1_CHECKS = {
    "check_rating_category_match": "The predicted rating_category must exactly equal the golden label's positive/neutral/negative value.",
    "check_response_length_limit": "The drafted response must be no longer than 600 characters.",
    "check_response_reads_empathetically": "The drafted response should read as a warm, professional acknowledgment of the reviewer's specific experience -- there's no single correct wording.",
    "check_contains_required_disclaimer": "For any response to a review mentioning an allergy or illness, the response must contain the required liability disclaimer sentence.",
}

# TODO 1: fill in "deterministic" or "non_deterministic" for each check.
exercise_1_answers = {
    "check_rating_category_match": "",       # TODO
    "check_response_length_limit": "",       # TODO
    "check_response_reads_empathetically": "",  # TODO
    "check_contains_required_disclaimer": "",   # TODO
}

# ---------------------------------------------------------------------------
# Exercise 2 -- Bias identification. Classify each scenario below as one
# of: "self_preference", "position", "verbosity", "drift".
# ---------------------------------------------------------------------------
EXERCISE_2_SCENARIOS = {
    "scenario_a": "The judge, built on the same model family as ReviewSense's response generator, consistently scores ReviewSense's own drafts higher than equally good human-written responses.",
    "scenario_b": "When the judge compares two draft responses side by side, it picks whichever one appeared first in the prompt slightly more often than chance would predict, even when the second is objectively better.",
    "scenario_c": "The judge gives a rambling 400-word response a higher tone score than a crisp, appropriate 80-word response saying the same thing.",
    "scenario_d": "The judge's agreement rate with human reviewers, measured quarterly, has fallen from 91% to 78% over the past year with no code changes to the judge itself.",
}

# TODO 2: fill in "self_preference", "position", "verbosity", or "drift"
# for each scenario above.
exercise_2_answers = {
    "scenario_a": "",  # TODO
    "scenario_b": "",  # TODO
    "scenario_c": "",  # TODO
    "scenario_d": "",  # TODO
}

# ---------------------------------------------------------------------------
# Exercise 3 -- Rubric quality audit. Classify each rubric description
# below as "anchored" (named levels with concrete descriptions of what
# each one looks like) or "vague" (a bare "rate this" instruction with
# no fixed reference).
# ---------------------------------------------------------------------------
EXERCISE_3_RUBRICS = {
    "rubric_a": "5 = names the specific issue, apologizes if warranted, and offers a concrete next step; 3 = polite but generic; 1 = defensive or dismissive tone.",
    "rubric_b": "Rate the response's quality from 1 to 5.",
    "rubric_c": "Score how good the tone is.",
    "rubric_d": "5 = matches the brand voice guide exactly and directly addresses every point in the review; 1 = ignores the review's actual content entirely.",
}

# TODO 3: fill in "anchored" or "vague" for each rubric above.
exercise_3_answers = {
    "rubric_a": "",  # TODO
    "rubric_b": "",  # TODO
    "rubric_c": "",  # TODO
    "rubric_d": "",  # TODO
}

# ---------------------------------------------------------------------------
# Exercise 4 (production-gear) -- Judge calibration arithmetic. Use
# judge_agreement_rate() below (already implemented) to compute the
# agreement rate between JUDGE_SCORES and HUMAN_SCORES, tolerance=1.
# ---------------------------------------------------------------------------
JUDGE_SCORES = [5, 4, 3, 5, 2, 4, 3, 5, 4, 1]
HUMAN_SCORES = [5, 4, 4, 5, 3, 4, 2, 5, 1, 5]


def judge_agreement_rate(judge_scores, human_scores, tolerance=1):
    paired = list(zip(judge_scores, human_scores))
    agree = sum(1 for j, h in paired if abs(j - h) <= tolerance)
    return agree / len(paired)


# TODO 4: call judge_agreement_rate() with JUDGE_SCORES and HUMAN_SCORES,
# tolerance=1, and assign the result here.
exercise_4_agreement_rate = None  # TODO: float

# ---------------------------------------------------------------------------
# Exercise 5 (production-gear) -- Trust-bar decision. Given the
# agreement rate you computed in Exercise 4 and the TRUST_BAR below,
# decide whether the judge is ready to score real traffic unsupervised
# (True) or not (False).
# ---------------------------------------------------------------------------
TRUST_BAR = 0.85

# TODO 5: True if exercise_4_agreement_rate >= TRUST_BAR, else False.
exercise_5_ready_for_production = None  # TODO: bool

# ---------------------------------------------------------------------------
# Exercise 6 (production-gear) -- Human-review sampling arithmetic.
# ReviewSense processes WEEKLY_VOLUME responses per week. Priority
# sampling flags PRIORITY_LOW_CONFIDENCE + PRIORITY_HIGH_STAKES +
# PRIORITY_CUSTOMER_FLAGGED cases for mandatory human review. The
# remaining volume gets a BASELINE_SAMPLE_RATE random baseline sample
# (rounded to the nearest whole case). Compute the TOTAL number of
# cases a human reviews in a typical week.
# ---------------------------------------------------------------------------
WEEKLY_VOLUME = 3000
PRIORITY_LOW_CONFIDENCE = 40
PRIORITY_HIGH_STAKES = 25
PRIORITY_CUSTOMER_FLAGGED = 15
BASELINE_SAMPLE_RATE = 0.02

# TODO 6: compute priority_count, remaining_volume, baseline_count
# (rounded), then their sum. Assign the final total here.
exercise_6_total_human_reviewed = None  # TODO: int

# ---------------------------------------------------------------------------
# Exercise 7 (production-gear) -- Escalation trigger classification. For
# each case attribute below, decide whether it should, on its own,
# trigger mandatory human review (True) or not (False).
# ---------------------------------------------------------------------------
EXERCISE_7_ATTRIBUTES = {
    "judge_confidence_low": "The judge reported low confidence in its own score for this case.",
    "case_category_high_stakes": "The review mentions a health, safety, or legal complaint (a high-stakes category).",
    "customer_flagged_unresolved": "The customer explicitly flagged the draft response as unhelpful.",
    "response_length_within_limit": "The drafted response is within the 600-character deterministic length limit.",
    "judge_score_is_5_out_of_5": "The judge gave the response a perfect 5/5 tone score.",
}

# TODO 7: fill in True (should trigger mandatory review) or False for
# each attribute above.
exercise_7_answers = {
    "judge_confidence_low": None,           # TODO
    "case_category_high_stakes": None,      # TODO
    "customer_flagged_unresolved": None,    # TODO
    "response_length_within_limit": None,   # TODO
    "judge_score_is_5_out_of_5": None,      # TODO
}

# ---------------------------------------------------------------------------
# Exercise 8 (production-gear) -- Method ordering. Given the four steps
# below out of order, put them back in this chapter's correct order
# (write the letters as a list, e.g. ["b", "a", "d", "c"]).
#   a. Calibrate the judge against a human-labeled reference set and
#      require it to clear a trust bar.
#   b. Confirm deterministic scoring genuinely can't work for this field.
#   c. Write an anchored rubric with named levels.
#   d. Fold the calibrated judge into the existing harness as a scoring
#      function.
# ---------------------------------------------------------------------------
exercise_8_order = []  # TODO: list of 4 letters in the correct order


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def score_exercise_1():
    key = {
        "check_rating_category_match": "deterministic",
        "check_response_length_limit": "deterministic",
        "check_response_reads_empathetically": "non_deterministic",
        "check_contains_required_disclaimer": "deterministic",
    }
    correct = sum(
        1 for k, v in key.items()
        if exercise_1_answers.get(k, "").strip().lower() == v
    )
    return correct, len(key)


def score_exercise_2():
    key = {
        "scenario_a": "self_preference",
        "scenario_b": "position",
        "scenario_c": "verbosity",
        "scenario_d": "drift",
    }
    correct = sum(
        1 for k, v in key.items()
        if exercise_2_answers.get(k, "").strip().lower() == v
    )
    return correct, len(key)


def score_exercise_3():
    key = {
        "rubric_a": "anchored",
        "rubric_b": "vague",
        "rubric_c": "vague",
        "rubric_d": "anchored",
    }
    correct = sum(
        1 for k, v in key.items()
        if exercise_3_answers.get(k, "").strip().lower() == v
    )
    return correct, len(key)


def score_exercise_4():
    expected = judge_agreement_rate(JUDGE_SCORES, HUMAN_SCORES, tolerance=1)  # 0.8
    correct = 1 if exercise_4_agreement_rate is not None and abs(exercise_4_agreement_rate - expected) < 1e-9 else 0
    return correct, 1


def score_exercise_5():
    expected = judge_agreement_rate(JUDGE_SCORES, HUMAN_SCORES, tolerance=1) >= TRUST_BAR
    correct = 1 if exercise_5_ready_for_production is expected else 0
    return correct, 1


def score_exercise_6():
    expected_priority = PRIORITY_LOW_CONFIDENCE + PRIORITY_HIGH_STAKES + PRIORITY_CUSTOMER_FLAGGED
    expected_baseline = round((WEEKLY_VOLUME - expected_priority) * BASELINE_SAMPLE_RATE)
    expected_total = expected_priority + expected_baseline
    correct = 1 if exercise_6_total_human_reviewed == expected_total else 0
    return correct, 1


def score_exercise_7():
    key = {
        "judge_confidence_low": True,
        "case_category_high_stakes": True,
        "customer_flagged_unresolved": True,
        "response_length_within_limit": False,
        "judge_score_is_5_out_of_5": False,
    }
    correct = sum(1 for k, v in key.items() if exercise_7_answers.get(k) is v)
    return correct, len(key)


def score_exercise_8():
    key = ["b", "c", "a", "d"]
    correct = 1 if [x.strip().lower() for x in exercise_8_order] == key else 0
    return correct, 1


def main():
    exercises = [
        ("Exercise 1 -- scoring-method classification", score_exercise_1),
        ("Exercise 2 -- bias identification", score_exercise_2),
        ("Exercise 3 -- rubric quality audit", score_exercise_3),
        ("Exercise 4 -- judge calibration arithmetic", score_exercise_4),
        ("Exercise 5 -- trust-bar decision", score_exercise_5),
        ("Exercise 6 -- human-review sampling arithmetic", score_exercise_6),
        ("Exercise 7 -- escalation trigger classification", score_exercise_7),
        ("Exercise 8 -- method ordering", score_exercise_8),
    ]

    total_correct = 0
    total_possible = 0
    print("Chapter 6 Exercises -- Score Report")
    print("=" * 60)
    for label, fn in exercises:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    if total_possible and total_correct == total_possible:
        print("Perfect score -- ReviewSense's judge-calibration and human-review discipline is fully reasoned through.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
