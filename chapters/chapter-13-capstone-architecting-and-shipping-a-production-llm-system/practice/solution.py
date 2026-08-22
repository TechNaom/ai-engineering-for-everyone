"""
Chapter 13 Practice Bank: Capstone: Architecting and Shipping a
Production LLM System -- SOLUTION (fully filled in, scores a perfect 8/8)

Eight short, independent scenarios, each its own fictional system -- none
of them Ombervale Freight & Logistics/QueueNote/StatusLine (the lesson) or
Larchgate Payments Network/DisputeNote/FraudReview (the exercises) again.
Each scenario is a few sentences and one composition judgment call. The
point isn't depth on one system -- it's speed and accuracy across many
different systems, the way a real architecture-review meeting actually
feels: a fast stream of different requests, each needing its own honest
read of the five profile facts, not a memorized answer.

Fill in each TODO below, then run:

    python3 starter.py
"""

# ---------------------------------------------------------------------------
# Scenario 1 -- Milbrandt Genomics Labs. "LabNote" drafts a first-pass
# summary of a lab report for internal scientists; a senior scientist
# always reviews and signs off before the summary is used for anything,
# and the tool makes one single LLM call with no chained steps. Should
# evaluation depth be "full" or "light" under this chapter's composition
# rule?
# ---------------------------------------------------------------------------
scenario_1_answer = "light"

# ---------------------------------------------------------------------------
# Scenario 2 (judgment) -- Copperlark Home Energy Cooperative. "BillAssist"
# drafts a reply that a customer-service rep reads out loud to a customer,
# live on the phone, verbatim -- the rep never edits or rewrites it before
# speaking it. Is this feature "user_facing" under this chapter's
# definition? Answer "true" or "false".
# ---------------------------------------------------------------------------
scenario_2_answer = "true"

# ---------------------------------------------------------------------------
# Scenario 3 -- Vesperfield Talent Recruiting. "ScreenNote" auto-rejects a
# candidate's application instantly based on its own screening decision,
# with no human review before the rejection email is sent. Is a wrong
# auto-rejection "instant" or "slow" to reverse?
# ---------------------------------------------------------------------------
scenario_3_answer = "slow"

# ---------------------------------------------------------------------------
# Scenario 4 (judgment) -- Thrumley Regional Utilities Commission.
# "PermitNote" first extracts the relevant regulation clauses for a permit
# application (step one), then drafts the approval/denial explanation from
# those extracted clauses (step two, using step one's real output). Is
# this feature "multi_step"? Answer "true" or "false".
# ---------------------------------------------------------------------------
scenario_4_answer = "true"

# ---------------------------------------------------------------------------
# Scenario 5 (judgment) -- Kestwick Agricultural Exchange. "TradeNote" is
# an internal, single-step tool (no chained steps) used only by Kestwick's
# own staff -- but roughly 2,500 traders check it every day for live grain
# prices. Under this chapter's widest-OR observability rule, should
# TradeNote's observability depth be "full" or "light", given it is
# neither user-facing nor multi-step?
# ---------------------------------------------------------------------------
scenario_5_answer = "full"

# ---------------------------------------------------------------------------
# Scenario 6 (production-gear) -- Pellucid Cloud Storage. "SupportTriage"
# drafts the first-pass reply a customer reads directly in a support
# ticket thread (no human edits it before the customer sees it), with
# roughly 3,000 tickets a day, generated asynchronously (the customer
# checks back later, not watching a live screen), where a wrong or
# confusing triage reply has already shaped the customer's expectations
# before anyone can fix it, and only one LLM call per ticket (no chained
# steps). Use compose_production_methods() below (already implemented) to
# compute its real depths.
# ---------------------------------------------------------------------------
def compose_production_methods(profile):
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


SUPPORTTRIAGE_PROFILE = {
    "user_facing": True, "traffic": "high", "real_time": False,
    "reversibility": "slow", "multi_step": False,
}

scenario_6_answer = compose_production_methods(SUPPORTTRIAGE_PROFILE)

# ---------------------------------------------------------------------------
# Scenario 7 (production-gear) -- Nordkeep Fisheries Cooperative.
# "ComplianceNote" gets roughly 340 real requests a day. Use
# classify_traffic() below (already implemented) to compute its real
# traffic tier.
# ---------------------------------------------------------------------------
def classify_traffic(daily_volume, threshold=500):
    return "high" if daily_volume >= threshold else "low"


scenario_7_answer = classify_traffic(340)

# ---------------------------------------------------------------------------
# Scenario 8 (production-gear) -- Ashenvale Home Warranty. Put these four
# steps of this chapter's composition method back into the correct order
# (write the letters as a list, e.g. ["p", "q", "r", "s"]):
#   p. Decide reliability-engineering depth from the same user-facing-
#      plus-real-time pair reliability actually cares about.
#   q. Decide deployment-pattern and observability depth last, letting
#      observability's bar stay the widest of the six.
#   r. Decide latency-engineering depth from real-time exposure combined
#      with being user-facing, not traffic alone.
#   s. Re-run the whole pass whenever the system's real shape changes.
# ---------------------------------------------------------------------------
scenario_8_order = ["r", "p", "q", "s"]


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def score():
    results = []
    results.append(("Scenario 1 (Milbrandt Genomics Labs)", scenario_1_answer.strip().lower() == "light", 1))
    results.append(("Scenario 2 (Copperlark Home Energy Cooperative, judgment)", scenario_2_answer.strip().lower() == "true", 1))
    results.append(("Scenario 3 (Vesperfield Talent Recruiting)", scenario_3_answer.strip().lower() == "slow", 1))
    results.append(("Scenario 4 (Thrumley Regional Utilities Commission, judgment)", scenario_4_answer.strip().lower() == "true", 1))
    results.append(("Scenario 5 (Kestwick Agricultural Exchange, judgment)", scenario_5_answer.strip().lower() == "full", 1))
    expected_6 = compose_production_methods(SUPPORTTRIAGE_PROFILE)
    results.append(("Scenario 6 (Pellucid Cloud Storage)", scenario_6_answer == expected_6, 1))
    expected_7 = classify_traffic(340)
    results.append(("Scenario 7 (Nordkeep Fisheries Cooperative)", scenario_7_answer == expected_7, 1))
    results.append(("Scenario 8 (Ashenvale Home Warranty)", [x.strip().lower() for x in scenario_8_order] == ["r", "p", "q", "s"], 1))
    return results


def main():
    print("Chapter 13 Practice Bank -- Score Report")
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
        print("Perfect score -- every scenario correctly composed.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
