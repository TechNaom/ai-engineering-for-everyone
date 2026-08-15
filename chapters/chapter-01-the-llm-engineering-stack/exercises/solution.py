"""
Chapter 1 Exercises: The LLM Engineering Stack -- REFERENCE SOLUTION

See starter.py for the full scenario description (ClearDesk, a fictional
internal IT-helpdesk assistant) and task instructions. This file is the
fully filled-in reference and scores a perfect 24/24 when run.
"""

STACK_LAYERS = {
    "L1": "Prompt / Interface",
    "L2": "Evaluation",
    "L3": "Cost / Latency",
    "L4": "Reliability",
    "L5": "Deployment",
    "L6": "Observability",
}

EXERCISE_1_FAILURES = {
    "no_diff_review": (
        "An engineer edited ClearDesk's prompt string directly in "
        "production code with no version history and no one else "
        "reviewing the change before it shipped."
    ),
    "no_golden_set": (
        "The only 'testing' before a prompt change ships is one "
        "engineer reading a handful of hand-picked outputs and deciding "
        "they look fine."
    ),
    "no_cost_baseline": (
        "Nobody can say what a ClearDesk ticket costs today, so a "
        "change that doubles token usage per ticket has no number to "
        "compare against until the monthly bill arrives."
    ),
    "no_fallback_on_bad_json": (
        "When the model returns malformed JSON, ClearDesk's router "
        "throws an unhandled exception and the ticket is lost, with no "
        "retry and no default queue."
    ),
    "full_traffic_deploy": (
        "Every prompt change goes live to 100% of tickets the moment "
        "it's merged, with no smaller-traffic exposure step first."
    ),
}

# Exercise 1: map each failure to its stack layer.
exercise_1_answers = {
    "no_diff_review": "L1",
    "no_golden_set": "L2",
    "no_cost_baseline": "L3",
    "no_fallback_on_bad_json": "L4",
    "full_traffic_deploy": "L5",
}

EXERCISE_2_PAIRS = [
    ("No evaluation layer (L2) before ship", "A regression reaching production undetected (L6 gap)"),
    ("No cost baseline (L3)", "A reliability bug in retry logic (L4)"),
    ("No staged deployment (L5)", "100% of traffic exposed to a bad change instead of 5%"),
]

# Exercise 2: layer-dependency reasoning.
# Pair 1: True -- no eval before ship means a bad change reaches prod, and
#   without observability that regression stays undetected longer.
# Pair 2: False -- a missing cost baseline and a retry-logic bug are
#   independent failures; one doesn't make the other harder to see.
# Pair 3: True -- no staged deployment directly causes full blast-radius
#   exposure; the two are the same failure described two ways.
exercise_2_answers = [True, False, True]

EXERCISE_3_FIXES = {
    "add_golden_set": "Build a set of 50 real, representative past tickets with known-correct routing, and run every prompt change against it before shipping.",
    "add_retry_wrapper": "Wrap the model call in a retry-with-backoff policy for transient network errors.",
    "add_llm_judge": "Use a second model call to grade whether each golden-set output's summary is accurate and on-topic, flagging low scores for human review.",
    "add_rate_limit": "Cap ClearDesk to 100 requests per minute to avoid overwhelming the downstream router.",
}

# Exercise 3: only the golden-set and LLM-as-judge fixes address Evaluation;
# a retry wrapper is Reliability (L4), a rate limit is Cost/Latency (L3).
exercise_3_answers = {
    "add_golden_set": True,
    "add_retry_wrapper": False,
    "add_llm_judge": True,
    "add_rate_limit": False,
}

INPUT_TOKENS_PER_TICKET = 600
OUTPUT_TOKENS_PER_TICKET = 150
TICKETS_PER_MONTH = 40_000
INPUT_PRICE_PER_MILLION = 2.00
OUTPUT_PRICE_PER_MILLION = 8.00

# Exercise 4: cost engineering arithmetic.
#   input cost  = 600 / 1,000,000 * $2.00  = $0.0012
#   output cost = 150 / 1,000,000 * $8.00  = $0.0012
#   per-ticket  = $0.0024
#   monthly     = $0.0024 * 40,000 = $96.00
exercise_4_cost_per_ticket = round(
    (INPUT_TOKENS_PER_TICKET / 1_000_000) * INPUT_PRICE_PER_MILLION
    + (OUTPUT_TOKENS_PER_TICKET / 1_000_000) * OUTPUT_PRICE_PER_MILLION,
    4,
)
exercise_4_monthly_cost = round(exercise_4_cost_per_ticket * TICKETS_PER_MONTH, 2)

# Exercise 5: a bounded retry with a safe fallback is the right first
# reliability control -- doing nothing ignores a real, recurring failure;
# a bigger model doesn't address a network-level timeout; silently dropping
# tickets is exactly Northfield's dead-letter-queue mistake from the lesson.
exercise_5_answer = "b"

# Exercise 6: a small-percentage canary with a real before/after comparison
# is this course's staged-deployment guidance; shipping to 100% and hoping,
# announcing in chat, or freezing forever all fail to balance shipping
# progress against blast-radius control.
exercise_6_answer = "b"

# Exercise 7: a concrete monitor needs both a metric and a threshold/
# comparison -- "average cost per ticket over the last hour compared
# against the trailing 7-day average, alerting if it exceeds 2x" names
# both.
exercise_7_monitor = (
    "Track average cost per ticket over a rolling 1-hour window and alert "
    "if it exceeds 2x the trailing 7-day average -- this would have caught "
    "Exercise 4's cost jump within the first hour of bad traffic instead "
    "of at the end of the billing month."
)

# Exercise 8: all six layers were considered across Exercises 1-7 above.
exercise_8_considered = {"L1", "L2", "L3", "L4", "L5", "L6"}


# ===========================================================================
# Scoring harness -- identical to starter.py, included so this file is
# runnable standalone.
# ===========================================================================

def score_exercise_1():
    key = {
        "no_diff_review": "L1",
        "no_golden_set": "L2",
        "no_cost_baseline": "L3",
        "no_fallback_on_bad_json": "L4",
        "full_traffic_deploy": "L5",
    }
    correct = sum(1 for k, v in key.items() if exercise_1_answers.get(k) == v)
    return correct, len(key)


def score_exercise_2():
    key = [True, False, True]
    correct = sum(
        1 for i, v in enumerate(key)
        if i < len(exercise_2_answers) and exercise_2_answers[i] is v
    )
    return correct, len(key)


def score_exercise_3():
    key = {
        "add_golden_set": True,
        "add_retry_wrapper": False,
        "add_llm_judge": True,
        "add_rate_limit": False,
    }
    correct = sum(1 for k, v in key.items() if exercise_3_answers.get(k) is v)
    return correct, len(key)


def score_exercise_4():
    correct = 0
    total = 2
    expected_per_ticket = round(
        (INPUT_TOKENS_PER_TICKET / 1_000_000) * INPUT_PRICE_PER_MILLION
        + (OUTPUT_TOKENS_PER_TICKET / 1_000_000) * OUTPUT_PRICE_PER_MILLION,
        4,
    )
    expected_monthly = round(expected_per_ticket * TICKETS_PER_MONTH, 2)
    if exercise_4_cost_per_ticket is not None and abs(exercise_4_cost_per_ticket - expected_per_ticket) < 0.0001:
        correct += 1
    if exercise_4_monthly_cost is not None and abs(exercise_4_monthly_cost - expected_monthly) < 0.5:
        correct += 1
    return correct, total


def score_exercise_5():
    correct = 1 if exercise_5_answer.strip().lower() == "b" else 0
    return correct, 1


def score_exercise_6():
    correct = 1 if exercise_6_answer.strip().lower() == "b" else 0
    return correct, 1


def score_exercise_7():
    text = exercise_7_monitor.lower()
    metric_words = ["cost", "spend", "token", "price", "bill"]
    threshold_words = ["average", "baseline", "threshold", "%", "percent", "x ", "2x", "3x", "double", "triple", "per hour", "hourly", "rolling"]
    has_metric = any(w in text for w in metric_words)
    has_threshold = any(w in text for w in threshold_words)
    correct = int(has_metric) + int(has_threshold)
    return correct, 2


def score_exercise_8():
    all_six = set(STACK_LAYERS.keys())
    correct = len(all_six & exercise_8_considered)
    return correct, len(all_six)


def main():
    exercises = [
        ("Exercise 1 -- map failures to stack layers", score_exercise_1),
        ("Exercise 2 -- layer dependency reasoning", score_exercise_2),
        ("Exercise 3 -- evaluate which fixes address Evaluation", score_exercise_3),
        ("Exercise 4 -- cost engineering arithmetic", score_exercise_4),
        ("Exercise 5 -- reliability control selection", score_exercise_5),
        ("Exercise 6 -- deployment rollout plan selection", score_exercise_6),
        ("Exercise 7 -- observability monitor design", score_exercise_7),
        ("Exercise 8 -- full-stack completeness check", score_exercise_8),
    ]

    total_correct = 0
    total_possible = 0
    print("Chapter 1 Exercises -- Score Report (REFERENCE SOLUTION)")
    print("=" * 60)
    for label, fn in exercises:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    print(f"Cost per ticket: ${exercise_4_cost_per_ticket} | Monthly cost: ${exercise_4_monthly_cost}")


if __name__ == "__main__":
    main()
