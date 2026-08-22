"""
Chapter 11 Practice Bank: Deployment Patterns for LLM Applications

Eight short, independent scenarios, each its own fictional system -- none
of them Hartwell Sports Media/RecapCast (the lesson) or Cobblestone
Grocers/AisleAssist (the exercises) again. Each scenario is a few
sentences and one judgment call about this chapter's deployment-pattern
discipline. The point isn't depth on one system -- it's speed and
accuracy across many different systems, the way triaging a real
deployment decision actually feels.

Fill in each TODO below, then run:

    python3 starter.py
"""

# ---------------------------------------------------------------------------
# Scenario 1 -- Widmore Freight Exchange. "LoadNote" has a brand-new
# summarization prompt that has never run against real dispatch traffic at
# all. Should it go to shadow first, or straight to a canary slice?
# Answer "shadow" or "canary".
# ---------------------------------------------------------------------------
scenario_1_answer = "shadow"

# ---------------------------------------------------------------------------
# Scenario 2 (judgment) -- Applecross Dental Group. "ReminderDraft"'s
# canary has cleared its full required sample size. Error rate is exactly
# at the 2x rollback ceiling (not over it), and latency is well within
# bounds. Per this chapter's discipline (rollback only when a ceiling is
# exceeded, not merely reached), should this promote, hold, or roll back?
# Answer "promote", "hold", or "rollback".
# ---------------------------------------------------------------------------
scenario_2_answer = "hold"

# ---------------------------------------------------------------------------
# Scenario 3 -- Fintry Credit Union. "DisputeBrief"'s latest change was a
# single, isolated model-version pointer update in its own dedicated
# config file; the previous model version is still deployed and callable.
# Is this state "cleanly_restorable" or "not_cleanly_restorable" by a
# revert alone?
# ---------------------------------------------------------------------------
scenario_3_answer = "cleanly_restorable"

# ---------------------------------------------------------------------------
# Scenario 4 -- Duskgrove Regional Airport Authority. "GateBrief" needs a
# change classified: adding a brand-new tool-calling dispatcher method
# that didn't exist before. Classify: "config_deploy" or "code_deploy"?
# ---------------------------------------------------------------------------
scenario_4_answer = "code_deploy"

# ---------------------------------------------------------------------------
# Scenario 5 (judgment) -- Rutherglen Water Authority. "MainAlert" pushes
# real-time pipe-break alerts to field crews. An engineer proposes
# skipping the canary stage entirely for a genuinely urgent one-line fix
# to a bug that is actively causing MainAlert to send NO alerts at all
# right now (worse than any plausible canary-stage risk), reasoning that
# "some real risk from skipping the canary is smaller than the certain,
# ongoing harm of zero alerts." Is that reasoning defensible for this
# specific, narrow case? Answer "yes" or "no".
# ---------------------------------------------------------------------------
scenario_5_answer = "yes"

# ---------------------------------------------------------------------------
# Scenario 6 (production-gear) -- Kellbrook Public Library. "CatalogBrief"
# needs a canary decision: sample_size=250, min_sample_size=250,
# error_count=2, baseline_error_rate=0.01, canary_p95_ms=505,
# baseline_p95_ms=500. Use canary_decision() below (already implemented).
# ---------------------------------------------------------------------------
def canary_decision(sample_size, min_sample_size, error_count, baseline_error_rate,
                     canary_p95_ms, baseline_p95_ms,
                     error_rate_multiplier=2.0, latency_regression_ratio=1.3):
    if sample_size < min_sample_size:
        return "hold"
    canary_error_rate = error_count / sample_size
    error_ceiling = baseline_error_rate * error_rate_multiplier
    latency_ceiling = baseline_p95_ms * latency_regression_ratio
    if canary_error_rate > error_ceiling or canary_p95_ms > latency_ceiling:
        return "rollback"
    if canary_error_rate <= baseline_error_rate and canary_p95_ms <= baseline_p95_ms * 1.1:
        return "promote"
    return "hold"


scenario_6_answer = canary_decision(250, 250, 2, 0.01, 505, 500)

# ---------------------------------------------------------------------------
# Scenario 7 (production-gear) -- Winterholt Senior Living. "CareNote" has
# logged an error_rate_spike signal of magnitude 2.0 against a threshold
# of 2.0. Use rollback_should_trigger() below (already implemented) to
# decide whether this should trigger a rollback.
# ---------------------------------------------------------------------------
def rollback_should_trigger(signal_kind, magnitude, threshold):
    if signal_kind == "manual_override":
        return True
    if signal_kind in {"error_rate_spike", "latency_regression"}:
        return magnitude >= threshold
    raise ValueError(f"unrecognized rollback signal kind: {signal_kind}")


scenario_7_answer = rollback_should_trigger("error_rate_spike", 2.0, 2.0)

# ---------------------------------------------------------------------------
# Scenario 8 (production-gear) -- Norwynn Auto Auction. Put these four
# steps of this chapter's deployment-pattern method back into the correct
# order (write the letters as a list, e.g. ["p", "q", "r", "s"]):
#   p. Define the rollback trigger in advance, as a real signal.
#   q. Shadow the change against real traffic before it's ever
#      user-facing.
#   r. Know exactly what a rollback restores, before you need it.
#   s. Canary the change to a small, real slice, with a stated decision
#      rule.
# ---------------------------------------------------------------------------
scenario_8_order = ["q", "s", "p", "r"]


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def score():
    results = []
    results.append(("Scenario 1 (Widmore Freight Exchange)", scenario_1_answer.strip().lower() == "shadow", 1))
    results.append(("Scenario 2 (Applecross Dental Group, judgment)", scenario_2_answer.strip().lower() == "hold", 1))
    results.append(("Scenario 3 (Fintry Credit Union)", scenario_3_answer.strip().lower() == "cleanly_restorable", 1))
    results.append(("Scenario 4 (Duskgrove Regional Airport Authority)", scenario_4_answer.strip().lower() == "code_deploy", 1))
    results.append(("Scenario 5 (Rutherglen Water Authority, judgment)", scenario_5_answer.strip().lower() == "yes", 1))
    expected_6 = canary_decision(250, 250, 2, 0.01, 505, 500)
    results.append(("Scenario 6 (Kellbrook Public Library)", scenario_6_answer == expected_6, 1))
    expected_7 = rollback_should_trigger("error_rate_spike", 2.0, 2.0)
    results.append(("Scenario 7 (Winterholt Senior Living)", scenario_7_answer == expected_7, 1))
    results.append(("Scenario 8 (Norwynn Auto Auction)", [x.strip().lower() for x in scenario_8_order] == ["q", "s", "p", "r"], 1))
    return results


def main():
    print("Chapter 11 Practice Bank -- Score Report")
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
