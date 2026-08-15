"""
Chapter 1 Practice Bank: The LLM Engineering Stack

Eight short, independent scenarios, each a different fictional system.
For each one, name the single stack layer (from STACK_LAYERS below) that
best explains the described gap. Fill in every TODO, then run:

    python3 starter.py

to see your score. Compare against solution.py for reference answers.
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
# Scenario 1 -- PulseNews
# An editorial team's headline-drafting assistant has its prompt inlined in
# three different microservices, each with a slightly different, silently
# drifted wording, with no single source of truth.
# ---------------------------------------------------------------------------
scenario_1_answer = ""  # TODO: e.g. "L1"

# ---------------------------------------------------------------------------
# Scenario 2 -- BrightPath Tutoring
# A tutoring bot's new explanation style was checked against three easy
# math problems before shipping; it turns out to give confidently wrong
# steps on harder problems that were never in the hand-picked sample.
# ---------------------------------------------------------------------------
scenario_2_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 3 -- Solstice Realty
# A property-description generator has no cap on output length, and a
# model update started producing noticeably longer descriptions overnight
# -- nobody notices until the month's bill is double the usual amount.
# ---------------------------------------------------------------------------
scenario_3_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 4 -- Anchorline Insurance
# A claims-summary assistant's model provider had a partial outage for 40
# minutes. The assistant had no fallback and no retry, so every claim
# submitted during that window silently failed with no summary generated
# and no alert to anyone.
# ---------------------------------------------------------------------------
scenario_4_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 5 -- Judgment -- Cedarview Bank
# A team wants to change their fraud-flagging assistant's prompt. They plan
# to ship it to 100% of transactions at 2 a.m. on a Friday, "when traffic is
# low, so if something's wrong we'll catch it before Monday." Is this an
# adequate substitute for a real staged rollout, or does a real gap remain?
# ---------------------------------------------------------------------------
scenario_5_answer = ""  # TODO: e.g. "L5" if a gap remains, or "" if the plan is adequate

# ---------------------------------------------------------------------------
# Scenario 6 -- Judgment -- Harborline Freight (prioritization)
# Two real, unequal gaps, only one fixable before next week's launch: (a)
# no golden-set evaluation exists for the new triage prompt, or (b) the
# system prompt is stored in plaintext in a config file that's technically
# world-readable on the deploy server but has never been accessed by
# anyone but the deploy pipeline. Which is the higher-priority fix for
# THIS chapter's stack (not a security course)?
# ---------------------------------------------------------------------------
scenario_6_answer = ""  # TODO: "a" or "b"

# ---------------------------------------------------------------------------
# Scenario 7 (production-gear) -- Meridian Health Records
# A clinical-notes summarizer has four candidate first investments. Which
# ONE most directly closes an Observability gap: (a) a bigger model, (b)
# structured per-request logging of prompt version/cost/latency, (c) a
# faster database, (d) a marketing redesign of the UI?
# ---------------------------------------------------------------------------
scenario_7_answer = ""  # TODO: "a", "b", "c", or "d"

# ---------------------------------------------------------------------------
# Scenario 8 (production-gear) -- Fernbrook Municipal Services
# A citizen-request triage bot's team ships prompt changes straight from a
# local laptop test to production, with no golden set, no canary, and no
# rollback plan, because "it's a small team and we move fast." Name BOTH
# stack layers most directly missing here (two layer IDs).
# ---------------------------------------------------------------------------
scenario_8_answers = []  # TODO: list of two layer IDs, e.g. ["L2", "L5"]


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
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
    print("Chapter 1 Practice Bank -- Score Report")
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
