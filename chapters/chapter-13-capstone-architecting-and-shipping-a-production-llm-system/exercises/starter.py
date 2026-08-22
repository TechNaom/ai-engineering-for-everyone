"""
Chapter 13 Exercises: Capstone: Architecting and Shipping a Production
LLM System

Scenario for these exercises (deliberately different from the lesson's
Ombervale Freight & Logistics/QueueNote/StatusLine hook, so you apply the
composition method fresh, not just recall the lesson's answers):

    Larchgate Payments Network is a fictional card-payments processor.
    Two of its teams each want an LLM feature. "DisputeNote" drafts the
    explanation letter sent directly to a cardholder after their
    transaction dispute is decided (approved or denied), using the real
    case data a human reviewer already assembled -- the cardholder never
    talks to a human about the letter itself, and a wrong or confusing
    explanation of a denial is exactly the kind of thing that turns into
    a real regulatory complaint. "FraudReview" is a small internal tool
    three fraud analysts use to re-run a suspicious-pattern query against
    a transaction while they're actively investigating a single case.

Fill in every TODO below, then run this file:

    python3 starter.py

to see your score. Compare against solution.py for reference answers.
"""

# ---------------------------------------------------------------------------
# Shared production code -- this chapter's own compose_production_methods(),
# already implemented and tested. Use it directly in the exercises below.
# ---------------------------------------------------------------------------
def compose_production_methods(profile):
    """Given a system profile (user_facing, traffic, real_time,
    reversibility, multi_step), decide the required depth ("full" or
    "light") for each of Chapters 5, 8, 9, 10, 11, and 12's own methods."""
    depths = {}
    depths["evaluation"] = "full" if (
        profile["user_facing"] or profile["reversibility"] == "slow"
        or profile["multi_step"]
    ) else "light"
    depths["cost_engineering"] = "full" if profile["traffic"] == "high" else "light"
    depths["latency_engineering"] = "full" if (
        profile["real_time"] and profile["user_facing"]
    ) else "light"
    depths["reliability_engineering"] = "full" if (
        profile["user_facing"] and profile["real_time"]
    ) else "light"
    depths["deployment_pattern"] = "full" if (
        profile["user_facing"] and profile["traffic"] == "high"
    ) else "light"
    depths["observability"] = "full" if (
        profile["multi_step"] or profile["traffic"] == "high"
        or profile["user_facing"]
    ) else "light"
    return depths


# ---------------------------------------------------------------------------
# Exercise 1 (judgment) -- multi_step classification. For each scenario,
# decide True or False: does this feature chain more than one LLM call or
# tool step, where an earlier step's error can compound into a later one?
# ---------------------------------------------------------------------------
EXERCISE_1_SCENARIOS = {
    "disputenote_letter": "DisputeNote first retrieves the dispute case's real decision data (a lookup step), then drafts the cardholder-facing explanation from it (a generation step).",
    "single_faq_lookup": "A tool answers 'what's your standard dispute-review timeframe' with one fixed, pre-written sentence -- no model call chains into another step.",
    "receipt_ocr_then_categorize": "A tool extracts line items from a receipt image (step one), then categorizes each line item into a spending category (step two, using step one's real output).",
    "single_summary_call": "A tool takes one support ticket's full text and returns one summary in a single model call, with no further steps after it.",
}

# TODO 1: fill in True or False for each scenario.
exercise_1_answers = {
    "disputenote_letter": None,          # TODO: bool
    "single_faq_lookup": None,           # TODO: bool
    "receipt_ocr_then_categorize": None, # TODO: bool
    "single_summary_call": None,         # TODO: bool
}

# ---------------------------------------------------------------------------
# Exercise 2 (judgment) -- user_facing classification. For each scenario,
# decide True or False: does an external end user consume the output
# directly, with nobody reviewing it first?
# ---------------------------------------------------------------------------
EXERCISE_2_SCENARIOS = {
    "disputenote_letter": "The drafted explanation is sent directly to the cardholder by DisputeNote, with no human reviewer reading it first.",
    "fraudreview_query": "FraudReview's output is read only by the Larchgate fraud analyst who ran the query, as part of their own internal investigation.",
    "internal_draft_for_editor": "A tool drafts a marketing email that a human marketing editor always reads, edits, and approves before any customer ever sees it.",
    "chatbot_on_public_site": "A chat widget on Larchgate's public merchant-signup page answers a prospective merchant's questions live, with no human in the loop.",
}

# TODO 2: fill in True or False for each scenario.
exercise_2_answers = {
    "disputenote_letter": None,          # TODO: bool
    "fraudreview_query": None,           # TODO: bool
    "internal_draft_for_editor": None,   # TODO: bool
    "chatbot_on_public_site": None,      # TODO: bool
}

# ---------------------------------------------------------------------------
# Exercise 3 (judgment) -- reversibility classification. For each scenario,
# decide "instant" (a bad output is trivially undone -- the person just
# tries again) or "slow" (a human or downstream system has already acted on
# it in a way that's genuinely hard to take back).
# ---------------------------------------------------------------------------
EXERCISE_3_SCENARIOS = {
    "disputenote_wrong_denial_reason": "A DisputeNote letter gives the cardholder a confusing, technically-inaccurate reason for their dispute denial; the cardholder reads it, forms a belief about why they lost, and may already be filing a regulatory complaint before anyone at Larchgate notices.",
    "fraudreview_bad_query_result": "FraudReview returns an unhelpful answer to an analyst's query; the analyst simply rephrases the query and tries again, thirty seconds later, with no downstream effect from the first attempt.",
    "auto_approved_high_value_dispute": "A drafted dispute resolution is auto-approved and funds are already released to the cardholder's account before any human reviews the case.",
    "internal_draft_for_editor": "A drafted marketing email goes to a human editor who catches and fixes any error before it's ever sent to a real customer.",
}

# TODO 3: fill in "instant" or "slow" for each scenario.
exercise_3_answers = {
    "disputenote_wrong_denial_reason": "",  # TODO: "instant" or "slow"
    "fraudreview_bad_query_result": "",     # TODO: "instant" or "slow"
    "auto_approved_high_value_dispute": "", # TODO: "instant" or "slow"
    "internal_draft_for_editor": "",        # TODO: "instant" or "slow"
}

# ---------------------------------------------------------------------------
# Exercise 4 (production-gear) -- Compose DisputeNote's real depth
# decisions. DisputeNote's real profile: user_facing=True, traffic="high"
# (roughly 2,000 letters/day), real_time=False (letters are generated and
# sent asynchronously, not while a cardholder waits on a screen),
# reversibility="slow" (per Exercise 3), multi_step=True (per Exercise 1).
# ---------------------------------------------------------------------------
DISPUTENOTE_PROFILE = {
    "user_facing": True, "traffic": "high", "real_time": False,
    "reversibility": "slow", "multi_step": True,
}

# TODO 4: call compose_production_methods() on DISPUTENOTE_PROFILE and
# assign the result.
exercise_4_disputenote_depths = None  # TODO: dict

# ---------------------------------------------------------------------------
# Exercise 5 (production-gear) -- Compose FraudReview's real depth
# decisions. FraudReview's real profile: user_facing=False, traffic="low"
# (three analysts, a handful of queries a day each), real_time=True (an
# analyst is actively waiting on the query result), reversibility="instant"
# (per Exercise 3's own logic), multi_step=False.
# ---------------------------------------------------------------------------
FRAUDREVIEW_PROFILE = {
    "user_facing": False, "traffic": "low", "real_time": True,
    "reversibility": "instant", "multi_step": False,
}

# TODO 5: call compose_production_methods() on FRAUDREVIEW_PROFILE and
# assign the result.
exercise_5_fraudreview_depths = None  # TODO: dict

# ---------------------------------------------------------------------------
# Exercise 6 (production-gear) -- Traffic-tier arithmetic. Use
# classify_traffic() below (already implemented) against three of
# Larchgate's own real daily-volume numbers.
# ---------------------------------------------------------------------------
def classify_traffic(daily_volume, threshold=500):
    return "high" if daily_volume >= threshold else "low"


# TODO 6: call classify_traffic() on each of these three real daily volumes
# and assign the results: DisputeNote (2000), FraudReview (12), a proposed
# new merchant-onboarding assistant (500 exactly).
exercise_6_disputenote_tier = None       # TODO: "high" or "low", classify_traffic(2000)
exercise_6_fraudreview_tier = None       # TODO: "high" or "low", classify_traffic(12)
exercise_6_onboarding_tier = None        # TODO: "high" or "low", classify_traffic(500)

# ---------------------------------------------------------------------------
# Exercise 7 (production-gear) -- Which rows actually need full depth. Use
# depths_requiring_full() below (already implemented) against
# exercise_4_disputenote_depths (from Exercise 4 -- complete that first).
# ---------------------------------------------------------------------------
def depths_requiring_full(depths):
    return sorted(k for k, v in depths.items() if v == "full")


# TODO 7: call depths_requiring_full() on exercise_4_disputenote_depths and
# assign the result.
exercise_7_disputenote_full_rows = None  # TODO: list of str

# ---------------------------------------------------------------------------
# Exercise 8 (production-gear) -- Method ordering. Given the four steps
# below out of order, put them back in this chapter's correct composition-
# method order.
#   a. Decide cost-engineering depth from traffic alone.
#   b. Always run Chapter 2's Design-Review Method first, in full.
#   c. Establish the real profile (user-facing, traffic, real-time,
#      reversibility, multi-step) before choosing anything else.
#   d. Decide evaluation depth from the profile, never skip it entirely.
# ---------------------------------------------------------------------------
exercise_8_order = []  # TODO: list of 4 letters in the correct order


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def score_exercise_1():
    key = {
        "disputenote_letter": True,
        "single_faq_lookup": False,
        "receipt_ocr_then_categorize": True,
        "single_summary_call": False,
    }
    correct = sum(1 for k, v in key.items() if exercise_1_answers.get(k) is v)
    return correct, len(key)


def score_exercise_2():
    key = {
        "disputenote_letter": True,
        "fraudreview_query": False,
        "internal_draft_for_editor": False,
        "chatbot_on_public_site": True,
    }
    correct = sum(1 for k, v in key.items() if exercise_2_answers.get(k) is v)
    return correct, len(key)


def score_exercise_3():
    key = {
        "disputenote_wrong_denial_reason": "slow",
        "fraudreview_bad_query_result": "instant",
        "auto_approved_high_value_dispute": "slow",
        "internal_draft_for_editor": "instant",
    }
    correct = sum(1 for k, v in key.items() if exercise_3_answers.get(k, "").strip().lower() == v)
    return correct, len(key)


def score_exercise_4():
    expected = compose_production_methods(DISPUTENOTE_PROFILE)
    correct = exercise_4_disputenote_depths == expected
    return int(correct), 1


def score_exercise_5():
    expected = compose_production_methods(FRAUDREVIEW_PROFILE)
    correct = exercise_5_fraudreview_depths == expected
    return int(correct), 1


def score_exercise_6():
    key = [
        (exercise_6_disputenote_tier, classify_traffic(2000)),
        (exercise_6_fraudreview_tier, classify_traffic(12)),
        (exercise_6_onboarding_tier, classify_traffic(500)),
    ]
    correct = sum(1 for got, want in key if got == want)
    return correct, len(key)


def score_exercise_7():
    if exercise_4_disputenote_depths is None:
        return 0, 1
    expected = depths_requiring_full(compose_production_methods(DISPUTENOTE_PROFILE))
    correct = exercise_7_disputenote_full_rows == expected
    return int(correct), 1


def score_exercise_8():
    key = ["b", "c", "d", "a"]
    correct = 1 if [x.strip().lower() for x in exercise_8_order] == key else 0
    return correct, 1


def main():
    exercises = [
        ("Exercise 1 -- multi_step classification judgment", score_exercise_1),
        ("Exercise 2 -- user_facing classification judgment", score_exercise_2),
        ("Exercise 3 -- reversibility classification judgment", score_exercise_3),
        ("Exercise 4 -- DisputeNote composition", score_exercise_4),
        ("Exercise 5 -- FraudReview composition", score_exercise_5),
        ("Exercise 6 -- traffic-tier arithmetic", score_exercise_6),
        ("Exercise 7 -- full-depth rows arithmetic", score_exercise_7),
        ("Exercise 8 -- method ordering", score_exercise_8),
    ]

    total_correct = 0
    total_possible = 0
    print("Chapter 13 Exercises -- Score Report")
    print("=" * 60)
    for label, fn in exercises:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    if total_possible and total_correct == total_possible:
        print("Perfect score -- Larchgate's composition decisions are fully reasoned through.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
