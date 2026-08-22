"""
Chapter 8 Practice Bank: Cost Engineering: Tokens, Caching, and Model Routing

Eight short, independent scenarios, each its own fictional system -- none
of them Kettleford Analytics/InsightLoop (the lesson) or Vesterly Mutual
Insurance/ClaimLine (the exercises) again. Each scenario is a few sentences
and one judgment call about this chapter's cost-engineering discipline.
The point isn't depth on one system -- it's speed and accuracy across many
different systems, the way triaging a real cost report actually feels.

Fill in each TODO below, then run:

    python3 starter.py
"""

# ---------------------------------------------------------------------------
# Scenario 1 -- Juniper Hollow Landscaping. Its "QuoteReply" tool includes
# a 600-token system prompt (service catalog, pricing rules, tone
# guidelines) that never changes between requests, resent in full on every
# single customer quote request. What caching approach fits this pattern:
# "exact_match", "semantic", or "no_cache"?
# ---------------------------------------------------------------------------
scenario_1_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 2 -- Lindenmoor Realty Group. "ListingDraft" gets a request:
# "What's the square footage of listing #4021?" -- a simple lookup, and
# the routing classifier reports 0.96 confidence. What's the correct
# routing outcome: "route_cheap", "route_expensive", or
# "escalate_uncertain"?
# ---------------------------------------------------------------------------
scenario_2_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 3 -- Underpass Regional Freight. "LoadNote" drafts a handoff
# note referencing one specific truck's specific load ID, specific route,
# and specific delivery time -- a combination that will never recur in
# that exact form. What caching approach fits: "exact_match", "semantic",
# or "no_cache"?
# ---------------------------------------------------------------------------
scenario_3_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 4 -- Yarrowfield Veterinary Clinic. "VisitSummary" receives a
# vaguely worded request the routing classifier can't confidently
# categorize -- reported confidence 0.38. What's the correct routing
# outcome: "route_cheap", "route_expensive", or "escalate_uncertain"?
# ---------------------------------------------------------------------------
scenario_4_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 5 (judgment) -- Zenith Coastal Aquarium. The team behind
# "VisitorFAQ" (general questions like ticket prices and opening hours)
# proposes enabling semantic caching with a loose similarity threshold,
# turned on by default for every question type, with no per-domain review.
# Given this chapter's own threshold-strategy discipline, is a loose
# default threshold a defensible choice specifically for this low-stakes,
# general-FAQ domain? Answer "yes" or "no".
# ---------------------------------------------------------------------------
scenario_5_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 6 (production-gear) -- Ridgemont Public Library. "CatalogAssist"
# resends a 500-token static prefix (branch hours, policies, catalog
# schema) on every one of 10 identical daily lookups for the same popular
# question. The first call writes the cache; the other 9 are hits. Uncached
# rate is $2.00/MTok, cached rate is $0.20/MTok (a 0.1x cache-read
# multiplier). Use cache_savings() below (already implemented) to compute
# the total daily dollar savings from caching this prefix.
# ---------------------------------------------------------------------------
def cache_savings(num_repeats, prefix_tokens, uncached_rate, cached_rate):
    hits = num_repeats - 1
    return (hits * prefix_tokens / 1_000_000) * (uncached_rate - cached_rate)


scenario_6_answer = None  # TODO: float, call cache_savings(10, 500, 2.00, 0.20)

# ---------------------------------------------------------------------------
# Scenario 7 (production-gear) -- Grovewell Bicycle Works. "RepairQuote"
# drafts a repair-cost estimate using 1,200 input tokens and 80 output
# tokens, on a cheap-tier model billed at $0.15/MTok input and $0.60/MTok
# output. Use request_cost() below (already implemented) to compute the
# real dollar cost of one request.
# ---------------------------------------------------------------------------
def request_cost(input_tokens, output_tokens, input_rate_per_mtok, output_rate_per_mtok):
    return (
        (input_tokens / 1_000_000) * input_rate_per_mtok
        + (output_tokens / 1_000_000) * output_rate_per_mtok
    )


scenario_7_answer = None  # TODO: float, call request_cost(1200, 80, 0.15, 0.60)

# ---------------------------------------------------------------------------
# Scenario 8 (production-gear) -- Ivywell Senior Care Network. Put these
# four steps of this chapter's cost-engineering method back into the
# correct order (write the letters as a list, e.g. ["x", "z", "w", "y"]):
#   w. Add caching for requests that are genuinely repeated.
#   x. Measure cost per request from real token counts before making any
#      change.
#   y. Re-measure per-request cost after the change to confirm it
#      actually helped.
#   z. Route the easy majority of requests to a cheaper model, escalating
#      uncertain ones.
# ---------------------------------------------------------------------------
scenario_8_order = []  # TODO: list of 4 letters in the correct order


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def score():
    results = []
    results.append(("Scenario 1 (Juniper Hollow Landscaping)", scenario_1_answer.strip().lower() == "exact_match", 1))
    results.append(("Scenario 2 (Lindenmoor Realty Group)", scenario_2_answer.strip().lower() == "route_cheap", 1))
    results.append(("Scenario 3 (Underpass Regional Freight)", scenario_3_answer.strip().lower() == "no_cache", 1))
    results.append(("Scenario 4 (Yarrowfield Veterinary Clinic)", scenario_4_answer.strip().lower() == "escalate_uncertain", 1))
    results.append(("Scenario 5 (Zenith Coastal Aquarium, judgment)", scenario_5_answer.strip().lower() == "yes", 1))
    expected_6 = cache_savings(10, 500, 2.00, 0.20)
    results.append(("Scenario 6 (Ridgemont Public Library)", scenario_6_answer is not None and abs(scenario_6_answer - expected_6) < 1e-9, 1))
    expected_7 = request_cost(1200, 80, 0.15, 0.60)
    results.append(("Scenario 7 (Grovewell Bicycle Works)", scenario_7_answer is not None and abs(scenario_7_answer - expected_7) < 1e-9, 1))
    results.append(("Scenario 8 (Ivywell Senior Care Network)", [x.strip().lower() for x in scenario_8_order] == ["x", "w", "z", "y"], 1))
    return results


def main():
    print("Chapter 8 Practice Bank -- Score Report")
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
