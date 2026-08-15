"""
Chapter 1 Practice Bank: The LLM Engineering Stack -- REFERENCE SOLUTION

See starter.py for the eight scenarios. This file fills in every TODO
with a correct reference answer and scores a perfect total when run:

    python3 solution.py
"""

STACK_LAYERS = {
    "L1": "Prompt / Interface",
    "L2": "Evaluation",
    "L3": "Cost / Latency",
    "L4": "Reliability",
    "L5": "Deployment",
    "L6": "Observability",
}

# Scenario 1 -- PulseNews: the prompt exists in three places with no single
# source of truth -- a Prompt/Interface (versioning) gap.
scenario_1_answer = "L1"

# Scenario 2 -- BrightPath Tutoring: shipped after checking only three easy,
# hand-picked problems instead of a representative golden set -- Evaluation.
scenario_2_answer = "L2"

# Scenario 3 -- Solstice Realty: no output-length cap, cost doubled silently
# after a model update, caught only in the monthly bill -- Cost / Latency.
scenario_3_answer = "L3"

# Scenario 4 -- Anchorline Insurance: no retry or fallback during a provider
# outage, claims silently failed -- Reliability.
scenario_4_answer = "L4"

# Scenario 5 -- Cedarview Bank (judgment): shipping to 100% of traffic at a
# quiet hour is still a full-blast-radius deploy with no comparison group
# and no gradual exposure -- a real Deployment gap remains regardless of
# the timing chosen.
scenario_5_answer = "L5"

# Scenario 6 -- Harborline Freight (judgment, prioritization): within this
# chapter's stack (not a security course), the missing golden-set
# evaluation (a) is the higher-priority fix -- it directly gates whether
# the new triage prompt is safe to ship at all. The config-file readability
# concern (b) is a real security-adjacent finding but out of this chapter's
# scope and, as described, has no evidence of actual exposure.
scenario_6_answer = "a"

# Scenario 7 (production-gear) -- Meridian Health Records: structured
# per-request logging of prompt version/cost/latency (b) is what directly
# builds Observability; a bigger model, a faster database, and a UI
# redesign don't touch whether the team can see what's happening.
scenario_7_answer = "b"

# Scenario 8 (production-gear) -- Fernbrook Municipal Services: no golden
# set before shipping (Evaluation, L2) and no canary/rollback (Deployment,
# L5) are the two most directly missing layers.
scenario_8_answers = ["L2", "L5"]


# ===========================================================================
# Scoring harness -- identical to starter.py.
# ===========================================================================

def score():
    results = []

    results.append(("Scenario 1 (PulseNews)", scenario_1_answer == "L1", 1))
    results.append(("Scenario 2 (BrightPath Tutoring)", scenario_2_answer == "L2", 1))
    results.append(("Scenario 3 (Solstice Realty)", scenario_3_answer == "L3", 1))
    results.append(("Scenario 4 (Anchorline Insurance)", scenario_4_answer == "L4", 1))
    results.append(("Scenario 5 (Cedarview Bank, judgment)", scenario_5_answer == "L5", 1))
    results.append(("Scenario 6 (Harborline Freight, judgment)", scenario_6_answer == "a", 1))
    results.append(("Scenario 7 (Meridian Health Records)", scenario_7_answer == "b", 1))

    s8_key = {"L2", "L5"}
    s8_given = set(scenario_8_answers)
    results.append(("Scenario 8 (Fernbrook Municipal Services)", s8_given == s8_key, 1))

    return results


def main():
    print("Chapter 1 Practice Bank -- Score Report (reference solution)")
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
