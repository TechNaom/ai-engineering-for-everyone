"""
Chapter 2 Exercises: System Design for LLM-Powered Features

Scenario for these exercises (deliberately different from the lesson's
Thornwell/PortfolioPilot hook, so you apply the method fresh, not just
recall the lesson's answers):

    Driftwood Grocers is a fictional online grocery delivery company.
    When an item in a customer's order is out of stock at pack time,
    its "SubSwap" assistant is supposed to text the customer a
    proposed substitute -- drawn from a live inventory system -- and
    wait for a yes/no reply (or auto-approve under a configured
    dollar-difference threshold) before the order gets packed. Nobody
    has designed SubSwap's architecture yet. That's your job in these
    exercises: apply Chapter 2's method, step by step.

Fill in every TODO below, then run this file:

    python3 starter.py

to see your score. Compare against solution.py for reference answers.
There's no hidden grading server -- the answer key lives in this file,
the same way the lesson's own tables are fully worked out for you to
check your reasoning against.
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
# Exercise 1 -- Request path classification. For each SubSwap scenario
# below, classify the request path as "sync", "async", or "streaming".
# ---------------------------------------------------------------------------
EXERCISE_1_SCENARIOS = {
    "nightly_substitution_report": (
        "Once a night, SubSwap generates a summary report of every "
        "substitution made that day, emailed to the store manager the "
        "next morning. Nobody is watching a screen waiting for it."
    ),
    "instant_swap_lookup": (
        "A warehouse packer taps 'find substitute' in an internal tool "
        "and needs a single short suggestion (a few words) back in "
        "under a second, while standing at the shelf."
    ),
    "customer_explanation_text": (
        "The customer-facing text message explaining why an item was "
        "swapped and what the replacement is -- a full paragraph the "
        "customer reads on their phone, composed by the model, sent as "
        "the only message (no back-and-forth typing indicator UI)."
    ),
}

# TODO 1: fill in "sync", "async", or "streaming" for each scenario above.
exercise_1_answers = {
    "nightly_substitution_report": "",  # TODO
    "instant_swap_lookup": "",          # TODO
    "customer_explanation_text": "",    # TODO
}

# ---------------------------------------------------------------------------
# Exercise 2 -- Deterministic vs. nondeterministic. For each SubSwap
# subtask below, decide whether it belongs in deterministic code (True)
# or is genuinely the model's job (False).
# ---------------------------------------------------------------------------
EXERCISE_2_SUBTASKS = {
    "current_stock_level": "Whether a given item is currently in stock at a specific warehouse.",
    "price_difference": "The dollar difference between the original item and a candidate substitute.",
    "phrasing_the_text_message": "Writing a friendly, clear text message explaining the proposed swap to the customer.",
    "auto_approve_decision": "Whether the price difference falls under the store's configured auto-approve threshold.",
    "interpreting_customer_reply": "Understanding whether a customer's free-text reply ('nah skip it') means yes or no.",
}

# TODO 2: fill in True (deterministic -- push to code) or False
# (nondeterministic -- the model's job) for each subtask above.
exercise_2_answers = {
    "current_stock_level": None,          # TODO
    "price_difference": None,             # TODO
    "phrasing_the_text_message": None,    # TODO
    "auto_approve_decision": None,        # TODO
    "interpreting_customer_reply": None,  # TODO
}

# ---------------------------------------------------------------------------
# Exercise 3 (production-gear: architecture decision) -- For each proposed
# Driftwood feature below, pick the ONE architecture that best fits, from:
# "prompt" (plain prompt + tool calling), "rag", "fine-tune", "agent".
# ---------------------------------------------------------------------------
EXERCISE_3_FEATURES = {
    "substitute_suggestion": (
        "SubSwap itself: given an out-of-stock item, call the live "
        "inventory API for candidates and have the model phrase one "
        "clear suggestion to the customer. Bounded, single-turn."
    ),
    "policy_qa": (
        "A customer-support feature answering 'what's Driftwood's "
        "substitution and refund policy for perishable items,' where "
        "the answer must be drawn from a frequently-updated internal "
        "policy handbook of hundreds of pages, with a citation."
    ),
    "receipt_tone_matching": (
        "A feature that rewrites every substitution text message to "
        "match Driftwood's exact brand voice guide, at very high "
        "volume, using the smallest/cheapest model that can reliably "
        "hold that specific tone without much prompting."
    ),
    "full_reorder_planning": (
        "A hypothetical future feature where the model has to decide, "
        "unprompted, across an unknown number of steps, how to "
        "re-plan an entire multi-item order (find substitutes, "
        "re-check the customer's stated dietary restrictions, "
        "re-total the cart, and decide whether to contact the "
        "customer at all) with no predefined code path."
    ),
}

# TODO 3: fill in "prompt", "rag", "fine-tune", or "agent" for each feature.
exercise_3_answers = {
    "substitute_suggestion": "",   # TODO
    "policy_qa": "",               # TODO
    "receipt_tone_matching": "",   # TODO
    "full_reorder_planning": "",   # TODO
}

# ---------------------------------------------------------------------------
# Exercise 4 (production-gear: failure-mode matching) -- Match each SubSwap
# failure mode to the ONE best first control, from:
#   a. Bounded retry, then a safe default (skip the item, flag for a human)
#   b. A secondary model provider behind a circuit breaker
#   c. Cap the substitution's price delta and require human review above it
#   d. Timeout the text-reply wait and treat silence as "no substitution"
# ---------------------------------------------------------------------------
EXERCISE_4_FAILURES = {
    "inventory_api_timeout": "The live inventory API times out on a lookup.",
    "primary_provider_outage": "The primary model provider has an outage during peak evening order volume.",
    "customer_never_replies": "A customer never replies to the substitution text before the packing deadline.",
    "expensive_swap_proposed": "A candidate substitute costs $9 more than the original item.",
}

# TODO 4: fill in "a", "b", "c", or "d" for each failure above.
exercise_4_answers = {
    "inventory_api_timeout": "",     # TODO
    "primary_provider_outage": "",   # TODO
    "customer_never_replies": "",    # TODO
    "expensive_swap_proposed": "",   # TODO
}

# ---------------------------------------------------------------------------
# Exercise 5 (production-gear: concurrency arithmetic) -- Driftwood expects
# 900 substitution lookups during its peak 15-minute evening packing window.
# Each synchronous, blocking call to the model (no streaming) takes an
# average of 3 seconds. Assuming requests arrive evenly across the window
# and each worker can only handle ONE blocking call at a time, compute the
# MINIMUM number of concurrent workers needed so no request has to wait
# for a free worker (round up to the nearest whole worker).
# ---------------------------------------------------------------------------
PEAK_WINDOW_SECONDS = 15 * 60
PEAK_REQUESTS = 900
AVG_CALL_SECONDS = 3

exercise_5_min_workers = None  # TODO: int

# ---------------------------------------------------------------------------
# Exercise 6 (production-gear: stack-layer mapping) -- Map five SubSwap
# design gaps to the single stack layer (L1-L6) each one is missing.
# ---------------------------------------------------------------------------
EXERCISE_6_GAPS = {
    "no_golden_set_for_swaps": "Nobody has a test set of real out-of-stock scenarios to check whether a redesigned substitution prompt still proposes sensible swaps before it ships.",
    "no_price_delta_monitor": "There's no real-time alert if the average price delta of approved substitutions starts drifting upward week over week.",
    "full_traffic_prompt_change": "A wording change to the substitution text message ships to 100% of tonight's packing run with no smaller exposure step first.",
    "no_versioned_prompt": "The substitution message template lives as a string with no change history or review requirement.",
    "no_fallback_on_api_failure": "When the inventory API fails, SubSwap has no fallback behavior defined at all -- the order just silently fails to pack.",
}

# TODO 6: fill in the stack layer ID (e.g. "L1") for each gap above.
exercise_6_answers = {
    "no_golden_set_for_swaps": "",     # TODO
    "no_price_delta_monitor": "",      # TODO
    "full_traffic_prompt_change": "",  # TODO
    "no_versioned_prompt": "",         # TODO
    "no_fallback_on_api_failure": "",  # TODO
}

# ---------------------------------------------------------------------------
# Exercise 7 (production-gear: method ordering) -- Chapter 2's design-review
# method has six ordered steps. Given the four steps below out of order,
# put them back in the chapter's correct order (write the letters as a
# list, e.g. ["b", "a", "d", "c"]).
#   a. Enumerate failure modes per component.
#   b. Restate the requirement as one job-to-be-done sentence.
#   c. Split every subtask into deterministic vs. nondeterministic.
#   d. Choose the request path (sync/async/streaming).
# ---------------------------------------------------------------------------
exercise_7_order = []  # TODO: list of 4 letters in the correct order

# ---------------------------------------------------------------------------
# Exercise 8 (production-gear: completeness check) -- Before SubSwap's
# design is considered final, confirm all six stack layers were at least
# considered. Fill in exercise_8_considered with all 6 "L1".."L6" IDs.
# ---------------------------------------------------------------------------
exercise_8_considered = set()  # TODO: add all 6 "L1".."L6" IDs


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def score_exercise_1():
    key = {
        "nightly_substitution_report": "async",
        "instant_swap_lookup": "sync",
        "customer_explanation_text": "streaming",
    }
    correct = sum(
        1 for k, v in key.items()
        if exercise_1_answers.get(k, "").strip().lower() == v
    )
    return correct, len(key)


def score_exercise_2():
    key = {
        "current_stock_level": True,
        "price_difference": True,
        "phrasing_the_text_message": False,
        "auto_approve_decision": True,
        "interpreting_customer_reply": False,
    }
    correct = sum(1 for k, v in key.items() if exercise_2_answers.get(k) is v)
    return correct, len(key)


def score_exercise_3():
    key = {
        "substitute_suggestion": "prompt",
        "policy_qa": "rag",
        "receipt_tone_matching": "fine-tune",
        "full_reorder_planning": "agent",
    }
    correct = sum(
        1 for k, v in key.items()
        if exercise_3_answers.get(k, "").strip().lower() == v
    )
    return correct, len(key)


def score_exercise_4():
    key = {
        "inventory_api_timeout": "a",
        "primary_provider_outage": "b",
        "customer_never_replies": "d",
        "expensive_swap_proposed": "c",
    }
    correct = sum(
        1 for k, v in key.items()
        if exercise_4_answers.get(k, "").strip().lower() == v
    )
    return correct, len(key)


def score_exercise_5():
    import math
    requests_per_second = PEAK_REQUESTS / PEAK_WINDOW_SECONDS
    expected = math.ceil(requests_per_second * AVG_CALL_SECONDS)
    correct = 1 if exercise_5_min_workers == expected else 0
    return correct, 1


def score_exercise_6():
    key = {
        "no_golden_set_for_swaps": "L2",
        "no_price_delta_monitor": "L6",
        "full_traffic_prompt_change": "L5",
        "no_versioned_prompt": "L1",
        "no_fallback_on_api_failure": "L4",
    }
    correct = sum(1 for k, v in key.items() if exercise_6_answers.get(k) == v)
    return correct, len(key)


def score_exercise_7():
    key = ["b", "d", "c", "a"]
    correct = 1 if [x.strip().lower() for x in exercise_7_order] == key else 0
    return correct, 1


def score_exercise_8():
    all_six = set(STACK_LAYERS.keys())
    correct = len(all_six & exercise_8_considered)
    return correct, len(all_six)


def main():
    exercises = [
        ("Exercise 1 -- request path classification", score_exercise_1),
        ("Exercise 2 -- deterministic vs. nondeterministic", score_exercise_2),
        ("Exercise 3 -- architecture decision", score_exercise_3),
        ("Exercise 4 -- failure-mode matching", score_exercise_4),
        ("Exercise 5 -- concurrency arithmetic", score_exercise_5),
        ("Exercise 6 -- stack-layer mapping", score_exercise_6),
        ("Exercise 7 -- method ordering", score_exercise_7),
        ("Exercise 8 -- full-stack completeness check", score_exercise_8),
    ]

    total_correct = 0
    total_possible = 0
    print("Chapter 2 Exercises -- Score Report")
    print("=" * 60)
    for label, fn in exercises:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    if total_possible and total_correct == total_possible:
        print("Perfect score -- SubSwap's design is fully reasoned through.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
