"""
Chapter 6 Practice Bank: LLM-as-Judge and Human-in-the-Loop Evaluation

Eight short, independent scenarios, each its own fictional system --
none of them Cascadeworks Software/TicketRecap (the lesson) or
Alderbrook Restaurant Group/ReviewSense (the exercises) again. Each
scenario is a few sentences and one judgment call about this chapter's
discipline. The point isn't depth on one system -- it's speed and
accuracy across many different systems, the way a real judge-and-
human-loop review actually feels.

Fill in each TODO below, then run:

    python3 starter.py
"""

# ---------------------------------------------------------------------------
# Scenario 1 -- Millbrook Public Library. Its "StackAssist" tool drafts a
# natural-language summary of a patron's chat with a librarian, for the
# branch manager to skim. There's no single correct wording for a good
# summary. Should the "does this summary read naturally" check be scored
# "deterministic" or "non_deterministic"?
# ---------------------------------------------------------------------------
scenario_1_answer = ""  # TODO: "deterministic" or "non_deterministic"

# ---------------------------------------------------------------------------
# Scenario 2 -- Sunderland Youth Soccer League. A judge scoring
# auto-drafted registration-inquiry replies is built on the same model
# family as the reply generator itself, and consistently rates the
# generator's own drafts higher than equally good human-written replies.
# Name the specific bias this is: "self_preference", "position",
# "verbosity", or "drift".
# ---------------------------------------------------------------------------
scenario_2_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 3 -- Foxglove Botanical Gardens. A judge comparing two
# candidate auto-replies to an event inquiry, side by side, picks
# whichever reply appeared first in the prompt more often than chance
# would predict, even when the second reply is objectively better. Name
# the specific bias: "self_preference", "position", "verbosity", or
# "drift".
# ---------------------------------------------------------------------------
scenario_3_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 4 -- Emberton Radio Network. A judge scoring drafted replies
# to listener complaints gives a rambling, 350-word reply a higher tone
# score than a clear, appropriate 70-word reply saying the same thing.
# Name the specific bias: "self_preference", "position", "verbosity", or
# "drift".
# ---------------------------------------------------------------------------
scenario_4_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 5 -- Woodmere Senior Living. A judge scoring drafted
# family-update notes was calibrated at 88% agreement with human
# reviewers eight months ago. Measured again today, with no code changes
# to the judge itself, agreement has fallen to 70%. Name the specific
# issue: "self_preference", "position", "verbosity", or "drift".
# ---------------------------------------------------------------------------
scenario_5_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 6 (judgment) -- Quarrytown Auto Auction. A judge scoring
# bidder-dispute explanation drafts reached 90% agreement with human
# labels at calibration time, six months ago. A manager proposes
# removing all human review from the pipeline permanently, citing that
# score. Is that a sound decision, per this chapter's discipline?
# Answer "yes" or "no".
# ---------------------------------------------------------------------------
scenario_6_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 7 (production-gear) -- Gantry Freight Brokers. "IncidentBrief"
# drafts carrier-incident report summaries for 1,200 shipments a week.
# Priority sampling flags 18 low-confidence judge scores, 12 high-stakes
# (cargo-damage) cases, and 5 customer-flagged cases for mandatory human
# review each week. The remaining volume gets a 3% random baseline
# sample, rounded to the nearest whole case. Compute the TOTAL number of
# cases a human reviews in a typical week.
# ---------------------------------------------------------------------------
scenario_7_answer = None  # TODO: int

# ---------------------------------------------------------------------------
# Scenario 8 (production-gear) -- Blythedale Museum of Natural History.
# Put these four steps of this chapter's judge-and-human-loop method
# back into the correct order (write the letters as a list, e.g.
# ["x", "z", "w", "y"]):
#   w. Actively test for and mitigate position and verbosity bias by
#      swapping comparison order.
#   x. Confirm deterministic scoring genuinely can't work for this
#      field.
#   y. Fold the calibrated judge into the existing harness as a scoring
#      function.
#   z. Write an anchored rubric with named, concrete levels.
# ---------------------------------------------------------------------------
scenario_8_order = []  # TODO: list of 4 letters in the correct order


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def score():
    results = []
    results.append(("Scenario 1 (Millbrook Public Library)", scenario_1_answer.strip().lower() == "non_deterministic", 1))
    results.append(("Scenario 2 (Sunderland Youth Soccer League)", scenario_2_answer.strip().lower() == "self_preference", 1))
    results.append(("Scenario 3 (Foxglove Botanical Gardens)", scenario_3_answer.strip().lower() == "position", 1))
    results.append(("Scenario 4 (Emberton Radio Network)", scenario_4_answer.strip().lower() == "verbosity", 1))
    results.append(("Scenario 5 (Woodmere Senior Living)", scenario_5_answer.strip().lower() == "drift", 1))
    results.append(("Scenario 6 (Quarrytown Auto Auction, judgment)", scenario_6_answer.strip().lower() == "no", 1))
    results.append(("Scenario 7 (Gantry Freight Brokers)", scenario_7_answer == 70, 1))
    results.append(("Scenario 8 (Blythedale Museum of Natural History)", [x.strip().lower() for x in scenario_8_order] == ["x", "z", "w", "y"], 1))
    return results


def main():
    print("Chapter 6 Practice Bank -- Score Report")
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
