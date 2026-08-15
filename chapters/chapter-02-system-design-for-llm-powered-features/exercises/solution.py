"""
Chapter 2 Exercises: System Design for LLM-Powered Features -- REFERENCE SOLUTION

See starter.py for the full scenario description and instructions. This
file is the completed reference answer key -- run it directly to see a
perfect score.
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
# Exercise 1 -- Request path classification.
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

exercise_1_answers = {
    "nightly_substitution_report": "async",
    "instant_swap_lookup": "sync",
    "customer_explanation_text": "streaming",
}

# ---------------------------------------------------------------------------
# Exercise 2 -- Deterministic vs. nondeterministic.
# ---------------------------------------------------------------------------
EXERCISE_2_SUBTASKS = {
    "current_stock_level": "Whether a given item is currently in stock at a specific warehouse.",
    "price_difference": "The dollar difference between the original item and a candidate substitute.",
    "phrasing_the_text_message": "Writing a friendly, clear text message explaining the proposed swap to the customer.",
    "auto_approve_decision": "Whether the price difference falls under the store's configured auto-approve threshold.",
    "interpreting_customer_reply": "Understanding whether a customer's free-text reply ('nah skip it') means yes or no.",
}

exercise_2_answers = {
    "current_stock_level": True,
    "price_difference": True,
    "phrasing_the_text_message": False,
    "auto_approve_decision": True,
    "interpreting_customer_reply": False,
}

# ---------------------------------------------------------------------------
# Exercise 3 (production-gear: architecture decision)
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

exercise_3_answers = {
    "substitute_suggestion": "prompt",
    "policy_qa": "rag",
    "receipt_tone_matching": "fine-tune",
    "full_reorder_planning": "agent",
}

# ---------------------------------------------------------------------------
# Exercise 4 (production-gear: failure-mode matching)
# ---------------------------------------------------------------------------
EXERCISE_4_FAILURES = {
    "inventory_api_timeout": "The live inventory API times out on a lookup.",
    "primary_provider_outage": "The primary model provider has an outage during peak evening order volume.",
    "customer_never_replies": "A customer never replies to the substitution text before the packing deadline.",
    "expensive_swap_proposed": "A candidate substitute costs $9 more than the original item.",
}

exercise_4_answers = {
    "inventory_api_timeout": "a",
    "primary_provider_outage": "b",
    "customer_never_replies": "d",
    "expensive_swap_proposed": "c",
}

# ---------------------------------------------------------------------------
# Exercise 5 (production-gear: concurrency arithmetic)
# ---------------------------------------------------------------------------
PEAK_WINDOW_SECONDS = 15 * 60
PEAK_REQUESTS = 900
AVG_CALL_SECONDS = 3

import math  # noqa: E402
exercise_5_min_workers = math.ceil((PEAK_REQUESTS / PEAK_WINDOW_SECONDS) * AVG_CALL_SECONDS)

# ---------------------------------------------------------------------------
# Exercise 6 (production-gear: stack-layer mapping)
# ---------------------------------------------------------------------------
EXERCISE_6_GAPS = {
    "no_golden_set_for_swaps": "Nobody has a test set of real out-of-stock scenarios to check whether a redesigned substitution prompt still proposes sensible swaps before it ships.",
    "no_price_delta_monitor": "There's no real-time alert if the average price delta of approved substitutions starts drifting upward week over week.",
    "full_traffic_prompt_change": "A wording change to the substitution text message ships to 100% of tonight's packing run with no smaller exposure step first.",
    "no_versioned_prompt": "The substitution message template lives as a string with no change history or review requirement.",
    "no_fallback_on_api_failure": "When the inventory API fails, SubSwap has no fallback behavior defined at all -- the order just silently fails to pack.",
}

exercise_6_answers = {
    "no_golden_set_for_swaps": "L2",
    "no_price_delta_monitor": "L6",
    "full_traffic_prompt_change": "L5",
    "no_versioned_prompt": "L1",
    "no_fallback_on_api_failure": "L4",
}

# ---------------------------------------------------------------------------
# Exercise 7 (production-gear: method ordering)
# ---------------------------------------------------------------------------
exercise_7_order = ["b", "d", "c", "a"]

# ---------------------------------------------------------------------------
# Exercise 8 (production-gear: completeness check)
# ---------------------------------------------------------------------------
exercise_8_considered = {"L1", "L2", "L3", "L4", "L5", "L6"}


# ===========================================================================
# Scoring harness -- identical to starter.py.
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
    expected = math.ceil((PEAK_REQUESTS / PEAK_WINDOW_SECONDS) * AVG_CALL_SECONDS)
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
    print("Chapter 2 Exercises -- Score Report (REFERENCE SOLUTION)")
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
