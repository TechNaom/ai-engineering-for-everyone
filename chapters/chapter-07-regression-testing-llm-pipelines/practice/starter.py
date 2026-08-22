"""
Chapter 7 Practice Bank: Regression Testing LLM Pipelines

Eight short, independent scenarios, each its own fictional system --
none of them Harrowgate Systems/ReleaseNote (the lesson) or Vaultridge
Bank/DisputeDraft (the exercises) again. Each scenario is a few
sentences and one judgment call about this chapter's regression-gate
discipline. The point isn't depth on one system -- it's speed and
accuracy across many different systems, the way reviewing a real gate's
decision actually feels.

Fill in each TODO below, then run:

    python3 starter.py
"""

# ---------------------------------------------------------------------------
# Scenario 1 -- Pemberton School District. Its "AttendanceNote" tool
# drafts a free-text note to a parent explaining an absence pattern --
# there's no single correct wording for a good note. Should the
# "does this note read clearly" check use a "zero_tolerance" or
# "tolerance_band" threshold?
# ---------------------------------------------------------------------------
scenario_1_answer = ""  # TODO: "zero_tolerance" or "tolerance_band"

# ---------------------------------------------------------------------------
# Scenario 2 -- Saltmere Marina Co-op. "BerthAssist" assigns a
# berth_number (a deterministic field, exact match against a golden
# label) to each incoming boat. This run's berth_number regresses from
# baseline. What's the correct gate outcome: "BLOCK",
# "NEEDS_HUMAN_REVIEW", or "PASS"?
# ---------------------------------------------------------------------------
scenario_2_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 3 -- Ironwood Furniture Makers. "OrderRecap" drafts a
# judge-scored order-summary field. This run's summary field regresses
# from baseline, and the judge reports HIGH confidence in its score.
# What's the correct gate outcome?
# ---------------------------------------------------------------------------
scenario_3_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 4 -- Glasswing Publishing House. "BlurbDraft" drafts a
# judge-scored back-cover blurb field. This run's blurb field regresses
# from baseline, and the judge reports LOW confidence in its score.
# What's the correct gate outcome?
# ---------------------------------------------------------------------------
scenario_4_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 5 (judgment) -- Thackeray Wealth Advisors. The team behind
# "SummaryNote" proposes updating the stored baseline to whatever the
# most recent run produced, after every single run, regardless of
# whether the gate passed, blocked, or escalated that run. Is this a
# sound baseline-management policy, per this chapter's discipline?
# Answer "yes" or "no".
# ---------------------------------------------------------------------------
scenario_5_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 6 (production-gear) -- Dunmore Dairy Cooperative.
# "BatchReport" has a judge-scored quality field with a baseline score
# of 0.82 and an allowed tolerance of 0.10 (a max acceptable drop of
# 0.10 before it counts as a regression). This run's candidate score is
# 0.65. Is this a regression? Answer "yes" or "no".
# ---------------------------------------------------------------------------
scenario_6_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 7 (production-gear) -- Oberlin Ferry Authority. "DelayNotice"
# has two fields: a deterministic decision_code field (baseline 1.0,
# threshold 0.0, i.e. zero tolerance) and a judge-scored explanation
# field (baseline 0.90, threshold 0.10). This run's decision_code
# scores 0.95 (one case now wrong) and the explanation field scores
# 0.88 (well within its tolerance band). What's the correct overall
# gate outcome: "BLOCK", "NEEDS_HUMAN_REVIEW", or "PASS"?
# ---------------------------------------------------------------------------
scenario_7_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 8 (production-gear) -- Brindlewood Pet Hospital Group. Put
# these four steps of this chapter's regression-gate method back into
# the correct order (write the letters as a list, e.g.
# ["x", "z", "w", "y"]):
#   w. Route low-confidence judge regressions to human review instead
#      of auto-deciding.
#   x. Set a per-field threshold before running any comparison.
#   y. Update the baseline only after the candidate is accepted.
#   z. Compute per-field deltas against the immutable baseline.
# ---------------------------------------------------------------------------
scenario_8_order = []  # TODO: list of 4 letters in the correct order


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def score():
    results = []
    results.append(("Scenario 1 (Pemberton School District)", scenario_1_answer.strip().lower() == "tolerance_band", 1))
    results.append(("Scenario 2 (Saltmere Marina Co-op)", scenario_2_answer.strip().upper() == "BLOCK", 1))
    results.append(("Scenario 3 (Ironwood Furniture Makers)", scenario_3_answer.strip().upper() == "BLOCK", 1))
    results.append(("Scenario 4 (Glasswing Publishing House)", scenario_4_answer.strip().upper() == "NEEDS_HUMAN_REVIEW", 1))
    results.append(("Scenario 5 (Thackeray Wealth Advisors, judgment)", scenario_5_answer.strip().lower() == "no", 1))
    results.append(("Scenario 6 (Dunmore Dairy Cooperative)", scenario_6_answer.strip().lower() == "yes", 1))
    results.append(("Scenario 7 (Oberlin Ferry Authority)", scenario_7_answer.strip().upper() == "BLOCK", 1))
    results.append(("Scenario 8 (Brindlewood Pet Hospital Group)", [x.strip().lower() for x in scenario_8_order] == ["x", "z", "w", "y"], 1))
    return results


def main():
    print("Chapter 7 Practice Bank -- Score Report")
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
