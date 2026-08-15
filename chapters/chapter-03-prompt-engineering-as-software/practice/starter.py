"""
Chapter 3 Practice Bank: Prompt Engineering as Software

Eight short, independent scenarios, each its own fictional system --
none of them Larkspur Outfitters/ReplyForge or Hollowridge
Media/DraftDesk again. Each scenario is a few sentences and one
judgment call about this chapter's discipline. The point isn't depth on
one system (that's what the exercises did) -- it's speed and accuracy
across many different systems, the way a real prompt-change review
actually feels.

Fill in each TODO, then run:

    python3 starter.py

to see your score. Compare against solution.py for reference answers.
"""

# ---------------------------------------------------------------------------
# Scenario 1 -- Ferncroft Veterinary Clinics (versioning)
# An on-call vet tech notices a formatting glitch in the after-hours
# triage prompt at 11pm and edits the live prompt string directly to fix
# it under time pressure, telling nobody. Even though it was urgent and
# small, does this still need to become a real, named version with a
# commit message, per this chapter's discipline? Answer "yes" or "no".
# ---------------------------------------------------------------------------
scenario_1_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 2 -- Bramhall Home Services (separation)
# Bramhall's booking-confirmation tone text is hardcoded as a string
# literal inside the same Python function that handles the incoming
# HTTP request. Is this a violation of this chapter's separation
# principle? Answer "yes" or "no".
# ---------------------------------------------------------------------------
scenario_2_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 3 -- Coldwater Kayak Co. (composition coverage)
# A complaint about the kayak-rental answers prompts a change to a
# shared base template that's also composed into the canoe and
# paddleboard category blocks. Before shipping, should the before/after
# check run against just the kayak category (where the complaint came
# from), or all three categories the base template is composed into?
# Answer "kayak_only" or "all".
# ---------------------------------------------------------------------------
scenario_3_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 4 -- Instep Footwear (diff-review checklist)
# A prompt diff removes the line "always recommend consulting the size
# chart before suggesting a specific size." Which checklist category
# from this chapter's diff-review discussion does this removal fall
# under? Answer "output_contract_change", "instruction_priority_shift",
# "weakened_guardrail", or "cost_latency_impact".
# ---------------------------------------------------------------------------
scenario_4_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 5 -- Judgment -- Nettlewood Nonprofit Alliance
# A team says: "we don't need a second person to review the prompt diff
# itself, since we already run a before/after output check." Per this
# chapter's own discussion of what a diff review catches that an output
# check can miss, is that reasoning sound? Answer "yes" or "no".
# ---------------------------------------------------------------------------
scenario_5_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 6 -- Judgment -- Sparrow Ridge Gaming
# A team wants to ship a prompt change to 100% of players immediately
# because "it passed all our before/after tests." Per this chapter's
# rollout guidance, is skipping a staged rollout because the tests
# passed a sound decision? Answer "yes" or "no".
# ---------------------------------------------------------------------------
scenario_6_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 7 (production-gear) -- Vantage Point Automotive
# Vantage Point's base template is composed into 6 vehicle-category
# blocks (sedan, SUV, truck, EV, hybrid, motorcycle). A change to the
# base template requires a before/after check against how many
# representative cases, at minimum?
# ---------------------------------------------------------------------------
scenario_7_answer = None  # TODO: int

# ---------------------------------------------------------------------------
# Scenario 8 (production-gear) -- Marrow & Finch Bakery Co.
# A proposed prompt change edits the exact, legally-reviewed allergen
# disclaimer block. Per this chapter's access-control principle, who
# should be an authorized approver for this specific change?
#   a. Any engineer with repository access
#   b. The intern who first noticed the wording felt awkward
#   c. A compliance/legal-designated approver
#   d. No one -- it can be auto-merged since it's just text
# Answer "a", "b", "c", or "d".
# ---------------------------------------------------------------------------
scenario_8_answer = ""  # TODO


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def score():
    results = []
    results.append(("Scenario 1 (Ferncroft Veterinary Clinics)", scenario_1_answer.strip().lower() == "yes", 1))
    results.append(("Scenario 2 (Bramhall Home Services)", scenario_2_answer.strip().lower() == "yes", 1))
    results.append(("Scenario 3 (Coldwater Kayak Co.)", scenario_3_answer.strip().lower() == "all", 1))
    results.append(("Scenario 4 (Instep Footwear)", scenario_4_answer.strip().lower() == "weakened_guardrail", 1))
    results.append(("Scenario 5 (Nettlewood Nonprofit Alliance, judgment)", scenario_5_answer.strip().lower() == "no", 1))
    results.append(("Scenario 6 (Sparrow Ridge Gaming, judgment)", scenario_6_answer.strip().lower() == "no", 1))
    results.append(("Scenario 7 (Vantage Point Automotive)", scenario_7_answer == 6, 1))
    results.append(("Scenario 8 (Marrow & Finch Bakery Co.)", scenario_8_answer.strip().lower() == "c", 1))
    return results


def main():
    print("Chapter 3 Practice Bank -- Score Report")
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
