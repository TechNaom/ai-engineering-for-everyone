"""
Chapter 8 Exercises: Cost Engineering: Tokens, Caching, and Model Routing

Scenario for these exercises (deliberately different from the lesson's
Kettleford Analytics/InsightLoop hook, so you apply the discipline fresh,
not just recall the lesson's answers):

    Vesterly Mutual Insurance is a fictional insurer. Its internal tool
    "ClaimLine" reads a claim decision and drafts a customer-facing
    explanation of what was approved, denied, or partially covered, and
    why. Engineering has a rough sense the tool costs more per month than
    it should, but no per-request breakdown yet -- these exercises apply
    this chapter's cost-engineering discipline to find out where.

Fill in every TODO below, then run this file:

    python3 starter.py

to see your score. Compare against solution.py for reference answers.
"""

# ---------------------------------------------------------------------------
# Exercise 1 -- Token-waste identification. For each ClaimLine practice
# below, decide whether it is "waste" (a real, fixable source of unneeded
# token spend) or "not_waste" (a necessary cost of answering correctly).
# ---------------------------------------------------------------------------
EXERCISE_1_PRACTICES = {
    "practice_resend_full_policy_doc": "The full 40-page policy document is resent as context on every single message, even though it never changes within a conversation.",
    "practice_include_claim_amount": "The customer's specific claim amount and claim ID are included as context so the drafted explanation is accurate to their actual claim.",
    "practice_1000_word_answers": "ClaimLine is instructed to always write a full 1,000-word explanation, even for a simple one-line coverage confirmation.",
    "practice_include_prior_turn": "A follow-up question like 'what about my deductible' includes the prior turn's text so the model knows what 'my deductible' refers to.",
}

# TODO 1: fill in "waste" or "not_waste" for each practice.
exercise_1_answers = {
    "practice_resend_full_policy_doc": "",  # TODO
    "practice_include_claim_amount": "",    # TODO
    "practice_1000_word_answers": "",       # TODO
    "practice_include_prior_turn": "",      # TODO
}

# ---------------------------------------------------------------------------
# Exercise 2 -- Caching-type classification. For each request pattern
# below, decide the right caching approach: "exact_match" (identical text,
# safe to cache byte-for-byte), "semantic" (same meaning, different
# wording, worth a similarity-based cache if the domain tolerates it), or
# "no_cache" (each request is genuinely unique -- caching it risks serving
# one customer's answer to another).
# ---------------------------------------------------------------------------
EXERCISE_2_PATTERNS = {
    "pattern_identical_faq": "Hundreds of different customers send the exact same text: 'What is my deductible?'",
    "pattern_reworded_faq": "Customers ask the same underlying question many different ways: 'what's my deductible', 'how much do I pay before coverage kicks in', 'deductible amount?'",
    "pattern_claim_specific": "A question referencing this one customer's specific claim number and dollar amount, which will never be asked in that exact form again.",
    "pattern_liability_explanation": "A drafted explanation of fault determination in an auto-injury claim, where small wording differences change the legal meaning.",
}

# TODO 2: fill in "exact_match", "semantic", or "no_cache" for each pattern.
exercise_2_answers = {
    "pattern_identical_faq": "",         # TODO
    "pattern_reworded_faq": "",          # TODO
    "pattern_claim_specific": "",        # TODO
    "pattern_liability_explanation": "", # TODO
}

# ---------------------------------------------------------------------------
# Exercise 3 -- Routing-decision classification. For each scenario below,
# decide the correct routing outcome: "route_cheap" (a simple task, high
# classifier confidence), "route_expensive" (a task that genuinely needs a
# stronger model, or a regulated/high-stakes domain), or
# "escalate_uncertain" (the classifier itself has low confidence, so
# escalate rather than guess).
# ---------------------------------------------------------------------------
EXERCISE_3_SCENARIOS = {
    "scenario_claim_status": "'What is the status of my claim?' -- a simple lookup, classifier confidence 0.94.",
    "scenario_multi_claim_settlement": "'Calculate my total settlement across three sub-claims with a deductible waiver and a subrogation offset applied.' -- genuine multi-step reasoning.",
    "scenario_ambiguous_request": "A vaguely worded request the classifier can't confidently categorize -- confidence 0.42.",
    "scenario_liability_explanation": "Drafting a fault-determination explanation for an injury claim -- a regulated, high-stakes domain regardless of classifier confidence.",
}

# TODO 3: fill in "route_cheap", "route_expensive", or "escalate_uncertain".
exercise_3_answers = {
    "scenario_claim_status": "",             # TODO
    "scenario_multi_claim_settlement": "",   # TODO
    "scenario_ambiguous_request": "",        # TODO
    "scenario_liability_explanation": "",    # TODO
}

# ---------------------------------------------------------------------------
# Exercise 4 (production-gear) -- Request-cost arithmetic. Use
# request_cost() below (already implemented) to compute the real dollar
# cost of one drafted ClaimLine explanation: 850 input tokens, 120 output
# tokens, on a cheap-tier model billed at $0.15/MTok input and $0.60/MTok
# output (GPT-4o mini rates, live-fetched this chapter's lesson session).
# ---------------------------------------------------------------------------
def request_cost(input_tokens, output_tokens, input_rate_per_mtok, output_rate_per_mtok):
    return (
        (input_tokens / 1_000_000) * input_rate_per_mtok
        + (output_tokens / 1_000_000) * output_rate_per_mtok
    )


# TODO 4: call request_cost() with the values above and assign the result.
exercise_4_request_cost = None  # TODO: float

# ---------------------------------------------------------------------------
# Exercise 5 (production-gear) -- Cache-savings arithmetic. ClaimLine's
# policy-summary prefix (300 tokens) is identical across 500 requests per
# day. The first request writes the cache (billed at the uncached rate);
# the remaining 499 are cache hits. Use cache_savings() (already
# implemented) with uncached rate $0.15/MTok and cached rate $0.075/MTok
# (GPT-4o mini standard vs. cached input, live-fetched this chapter's
# lesson session) to compute the total daily dollar savings from caching
# just this prefix.
# ---------------------------------------------------------------------------
def cache_savings(num_repeats, prefix_tokens, uncached_rate, cached_rate):
    hits = num_repeats - 1
    return (hits * prefix_tokens / 1_000_000) * (uncached_rate - cached_rate)


# TODO 5: call cache_savings() with the values above and assign the result.
exercise_5_cache_savings = None  # TODO: float

# ---------------------------------------------------------------------------
# Exercise 6 (production-gear) -- Routing-savings arithmetic. ClaimLine
# handles 1,000 conversations/day, each averaging 400 input tokens and 60
# output tokens. Today, every conversation runs on an expensive model
# ($2.50/MTok input, $10.00/MTok output -- GPT-4o rates). If 80% of that
# traffic were routed to a cheap model instead ($0.15/MTok input,
# $0.60/MTok output -- GPT-4o mini rates), with the remaining 20% still
# escalating to the expensive model, use routing_savings() (already
# implemented) to compute the total daily dollar savings.
# ---------------------------------------------------------------------------
def routing_savings(daily_conversations, input_tokens, output_tokens,
                     cheap_in, cheap_out, exp_in, exp_out, frac_cheap):
    cost_without_routing = daily_conversations * request_cost(
        input_tokens, output_tokens, exp_in, exp_out
    )
    cheap_count = daily_conversations * frac_cheap
    exp_count = daily_conversations - cheap_count
    cost_with_routing = (
        cheap_count * request_cost(input_tokens, output_tokens, cheap_in, cheap_out)
        + exp_count * request_cost(input_tokens, output_tokens, exp_in, exp_out)
    )
    return cost_without_routing - cost_with_routing


# TODO 6: call routing_savings() with the values above and assign the result.
exercise_6_routing_savings = None  # TODO: float

# ---------------------------------------------------------------------------
# Exercise 7 (production-gear) -- Threshold-strategy classification. For
# each domain below, decide whether a semantic cache should use a "loose"
# similarity threshold (favor savings, low risk if occasionally wrong) or
# a "strict" one (favor accuracy, high cost if wrong).
# ---------------------------------------------------------------------------
EXERCISE_7_DOMAINS = {
    "domain_hardware_faq": "A general FAQ chatbot for a hardware store answering questions like 'what are your store hours'.",
    "domain_symptom_triage": "A medical symptom-triage assistant deciding how urgently a patient should seek care.",
    "domain_internal_analytics": "An internal dashboard tool answering repeated, low-stakes business questions like 'what was Q2 revenue'.",
    "domain_liability_explanation": "A tool drafting legal-liability explanations for insurance claims.",
}

# TODO 7: fill in "loose" or "strict" for each domain.
exercise_7_answers = {
    "domain_hardware_faq": "",          # TODO
    "domain_symptom_triage": "",        # TODO
    "domain_internal_analytics": "",    # TODO
    "domain_liability_explanation": "", # TODO
}

# ---------------------------------------------------------------------------
# Exercise 8 (production-gear) -- Method ordering. Given the four steps
# below out of order, put them back in this chapter's correct order
# (write the letters as a list, e.g. ["b", "a", "d", "c"]).
#   a. Route the easy majority of requests to a cheaper model, escalating
#      uncertain ones.
#   b. Re-measure per-request cost after the change to confirm it
#      actually helped.
#   c. Measure cost per request from real token counts before making any
#      change.
#   d. Add caching for requests that are genuinely repeated.
# ---------------------------------------------------------------------------
exercise_8_order = []  # TODO: list of 4 letters in the correct order


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def score_exercise_1():
    key = {
        "practice_resend_full_policy_doc": "waste",
        "practice_include_claim_amount": "not_waste",
        "practice_1000_word_answers": "waste",
        "practice_include_prior_turn": "not_waste",
    }
    correct = sum(
        1 for k, v in key.items()
        if exercise_1_answers.get(k, "").strip().lower() == v
    )
    return correct, len(key)


def score_exercise_2():
    key = {
        "pattern_identical_faq": "exact_match",
        "pattern_reworded_faq": "semantic",
        "pattern_claim_specific": "no_cache",
        "pattern_liability_explanation": "no_cache",
    }
    correct = sum(
        1 for k, v in key.items()
        if exercise_2_answers.get(k, "").strip().lower() == v
    )
    return correct, len(key)


def score_exercise_3():
    key = {
        "scenario_claim_status": "route_cheap",
        "scenario_multi_claim_settlement": "route_expensive",
        "scenario_ambiguous_request": "escalate_uncertain",
        "scenario_liability_explanation": "route_expensive",
    }
    correct = sum(
        1 for k, v in key.items()
        if exercise_3_answers.get(k, "").strip().lower() == v
    )
    return correct, len(key)


def score_exercise_4():
    expected = request_cost(850, 120, 0.15, 0.60)
    correct = (
        exercise_4_request_cost is not None
        and abs(exercise_4_request_cost - expected) < 1e-9
    )
    return int(correct), 1


def score_exercise_5():
    expected = cache_savings(500, 300, 0.15, 0.075)
    correct = (
        exercise_5_cache_savings is not None
        and abs(exercise_5_cache_savings - expected) < 1e-9
    )
    return int(correct), 1


def score_exercise_6():
    expected = routing_savings(1000, 400, 60, 0.15, 0.60, 2.50, 10.00, 0.8)
    correct = (
        exercise_6_routing_savings is not None
        and abs(exercise_6_routing_savings - expected) < 1e-6
    )
    return int(correct), 1


def score_exercise_7():
    key = {
        "domain_hardware_faq": "loose",
        "domain_symptom_triage": "strict",
        "domain_internal_analytics": "loose",
        "domain_liability_explanation": "strict",
    }
    correct = sum(
        1 for k, v in key.items()
        if exercise_7_answers.get(k, "").strip().lower() == v
    )
    return correct, len(key)


def score_exercise_8():
    key = ["c", "d", "a", "b"]
    correct = 1 if [x.strip().lower() for x in exercise_8_order] == key else 0
    return correct, 1


def main():
    exercises = [
        ("Exercise 1 -- token-waste identification", score_exercise_1),
        ("Exercise 2 -- caching-type classification", score_exercise_2),
        ("Exercise 3 -- routing-decision classification", score_exercise_3),
        ("Exercise 4 -- request-cost arithmetic", score_exercise_4),
        ("Exercise 5 -- cache-savings arithmetic", score_exercise_5),
        ("Exercise 6 -- routing-savings arithmetic", score_exercise_6),
        ("Exercise 7 -- threshold-strategy classification", score_exercise_7),
        ("Exercise 8 -- method ordering", score_exercise_8),
    ]

    total_correct = 0
    total_possible = 0
    print("Chapter 8 Exercises -- Score Report")
    print("=" * 60)
    for label, fn in exercises:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    if total_possible and total_correct == total_possible:
        print("Perfect score -- ClaimLine's cost-engineering plan is fully reasoned through.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
