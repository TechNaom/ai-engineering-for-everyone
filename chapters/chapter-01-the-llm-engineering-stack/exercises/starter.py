"""
Chapter 1 Exercises: The LLM Engineering Stack

Scenario for these exercises (deliberately different from the lesson's
Northfield/Wayfinder hook, so you apply the framework fresh, not just
recall the lesson's answers):

    ClearDesk is a fictional internal IT-helpdesk assistant. Employees
    message it in a support portal; it reads the ticket and returns a
    structured JSON decision for a downstream router: which team queue
    to route to, a one-line summary, and a priority score. ClearDesk
    calls a hosted model API (not a local one) for every ticket, at
    real per-token cost.

Fill in every TODO below, then run this file:

    python3 starter.py

to see your score. Compare against solution.py for reference answers.
There's no hidden grading server -- the answer key lives in this file,
the same way the lesson's own walkthrough table is fully worked out for
you to check your reasoning against.
"""

STACK_LAYERS = {
    "L1": "Prompt / Interface",
    "L2": "Evaluation",
    "L3": "Cost / Latency",
    "L4": "Reliability",
    "L5": "Deployment",
    "L6": "Observability",
}

# ---------------------------------------------------------------------------
# Exercise 1 -- Map five ClearDesk failure descriptions to the single stack
# layer that best explains each one. Use the layer IDs above (e.g. "L1").
# ---------------------------------------------------------------------------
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

# TODO 1: fill in the stack layer ID (e.g. "L1") that best explains each
# failure above.
exercise_1_answers = {
    "no_diff_review": "",        # TODO
    "no_golden_set": "",         # TODO
    "no_cost_baseline": "",      # TODO
    "no_fallback_on_bad_json": "",  # TODO
    "full_traffic_deploy": "",   # TODO
}

# ---------------------------------------------------------------------------
# Exercise 2 -- Layer dependency. For each pair of layers below, decide
# whether the FIRST layer failing would make the SECOND layer's problem
# harder to catch (True) or the two are independent (False).
# ---------------------------------------------------------------------------
EXERCISE_2_PAIRS = [
    ("No evaluation layer (L2) before ship", "A regression reaching production undetected (L6 gap)"),
    ("No cost baseline (L3)", "A reliability bug in retry logic (L4)"),
    ("No staged deployment (L5)", "100% of traffic exposed to a bad change instead of 5%"),
]

# TODO 2: fill in True/False for each pair above, in order.
exercise_2_answers = [
    None,  # TODO -- no eval -> undetected regression
    None,  # TODO -- no cost baseline -> retry bug (independent?)
    None,  # TODO -- no staged deploy -> full blast radius
]

# ---------------------------------------------------------------------------
# Exercise 3 (production-gear: evaluation) -- Given four candidate fixes for
# ClearDesk, mark which ones actually address the Evaluation layer (True)
# versus which ones don't (False).
# ---------------------------------------------------------------------------
EXERCISE_3_FIXES = {
    "add_golden_set": "Build a set of 50 real, representative past tickets with known-correct routing, and run every prompt change against it before shipping.",
    "add_retry_wrapper": "Wrap the model call in a retry-with-backoff policy for transient network errors.",
    "add_llm_judge": "Use a second model call to grade whether each golden-set output's summary is accurate and on-topic, flagging low scores for human review.",
    "add_rate_limit": "Cap ClearDesk to 100 requests per minute to avoid overwhelming the downstream router.",
}

# TODO 3: fill in True/False for each fix above -- does it address the
# Evaluation layer specifically?
exercise_3_answers = {
    "add_golden_set": None,   # TODO
    "add_retry_wrapper": None,  # TODO
    "add_llm_judge": None,    # TODO
    "add_rate_limit": None,   # TODO
}

# ---------------------------------------------------------------------------
# Exercise 4 (production-gear: cost engineering) -- ClearDesk handles 40,000
# tickets/month. Each ticket currently averages 600 input tokens and 150
# output tokens. Using GPT-4.1 pricing cited in the lesson ($2.00 / 1M input
# tokens, $8.00 / 1M output tokens), compute:
#   (a) cost per ticket in dollars (round to 4 decimal places)
#   (b) total monthly cost in dollars (round to 2 decimal places)
# ---------------------------------------------------------------------------
INPUT_TOKENS_PER_TICKET = 600
OUTPUT_TOKENS_PER_TICKET = 150
TICKETS_PER_MONTH = 40_000
INPUT_PRICE_PER_MILLION = 2.00
OUTPUT_PRICE_PER_MILLION = 8.00

exercise_4_cost_per_ticket = None    # TODO: float, rounded to 4 decimals
exercise_4_monthly_cost = None       # TODO: float, rounded to 2 decimals

# ---------------------------------------------------------------------------
# Exercise 5 (production-gear: reliability) -- The model API ClearDesk calls
# times out on roughly 1 in 200 requests under normal load. Pick the ONE
# option below that is the most appropriate first reliability control to add
# (write the option's key, e.g. "b").
#   a. Do nothing -- 1 in 200 is rare enough to ignore.
#   b. Add a bounded retry (e.g. up to 2 retries with backoff) before
#      falling back to a safe default queue assignment.
#   c. Switch ClearDesk to a bigger, slower model, hoping it times out less.
#   d. Silently drop any ticket that times out.
# ---------------------------------------------------------------------------
exercise_5_answer = ""  # TODO: "a", "b", "c", or "d"

# ---------------------------------------------------------------------------
# Exercise 6 (production-gear: deployment) -- ClearDesk's team wants to ship
# a prompt change that meaningfully alters routing behavior. Pick the ONE
# rollout plan below that best matches this course's staged-deployment
# guidance (write the option's key).
#   a. Ship to 100% of traffic immediately; roll back only if someone
#      complains.
#   b. Ship to 5% of traffic for 24 hours, compare routing-accuracy and
#      cost/latency against the current version, then expand gradually.
#   c. Announce the change in a team chat, then ship whenever convenient.
#   d. Never ship prompt changes; freeze the prompt permanently.
# ---------------------------------------------------------------------------
exercise_6_answer = ""  # TODO: "a", "b", "c", or "d"

# ---------------------------------------------------------------------------
# Exercise 7 (production-gear: observability) -- Name ONE concrete monitor
# (a specific metric plus a specific threshold or comparison) that would
# have caught Exercise 4's cost math going wrong in production within an
# hour, not at the end of the month. Must mention both a metric AND a
# threshold/comparison to pass the check.
# ---------------------------------------------------------------------------
exercise_7_monitor = ""  # TODO: one concrete sentence

# ---------------------------------------------------------------------------
# Exercise 8 (production-gear: rollout/completeness gate) -- Before a
# production LLM feature ships, a real team checks that every one of the 6
# stack layers was at least considered (even if the answer for one is "not
# applicable here, because..."). Fill in exercise_8_considered with all 6
# layer IDs you considered while working through Exercises 1-7 above.
# ---------------------------------------------------------------------------
exercise_8_considered = set()  # TODO: add all 6 "L1".."L6" IDs


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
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
    print("Chapter 1 Exercises -- Score Report")
    print("=" * 60)
    for label, fn in exercises:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    if total_possible and total_correct == total_possible:
        print("Perfect score -- every failure correctly mapped to the stack.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
