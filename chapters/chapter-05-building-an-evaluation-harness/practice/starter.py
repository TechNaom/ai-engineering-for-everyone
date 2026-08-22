"""
Chapter 5 Practice Bank: Building an Evaluation Harness

Eight short, independent scenarios, each its own fictional system --
none of them Sable Ridge Insurance/ClaimScribe (the lesson) or
Copperfield Municipal Transit/RiderLine (the exercises) again. Each
scenario is a few sentences and one judgment call about this chapter's
discipline. The point isn't depth on one system (that's what the
exercises did) -- it's speed and accuracy across many different
systems, the way a real eval-harness review actually feels: a fast
parade of "is this golden set, this scoring call, this cadence, this
interface actually sound" questions across a whole backlog of systems.

Fill in each TODO, then run:

    python3 starter.py

to see your score. Compare against solution.py for reference answers.
"""

# ---------------------------------------------------------------------------
# Scenario 1 -- Fairhaven Municipal Water Utility (golden-set coverage audit)
# Fairhaven's "LeakWatch" tool triages resident leak reports into severity
# levels (minor, moderate, major, emergency). Its golden set already has
# six cases covering "moderate severity, residential single-family"
# reports. A team proposes adding a seventh case: also "moderate
# severity, residential single-family," worded differently but testing
# the identical scenario as the six existing cases. Is this a
# "good_addition" or "redundant"? Answer with the category name.
# ---------------------------------------------------------------------------
scenario_1_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 2 -- Briarcliff Dental Group (scoring-method classification)
# Briarcliff's "ChartNote" tool drafts visit notes from a hygienist's
# spoken observations. One check requires the free-text clinical
# narrative paragraph to read as a natural, professional paraphrase of
# what the hygienist said -- there's no single correct wording. Per
# this chapter's scoring rule, should this check be scored
# "deterministic" or "non_deterministic"?
# ---------------------------------------------------------------------------
scenario_2_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 3 -- Kestrel Peak Ski Resort (smoke test vs. real eval)
# Kestrel Peak's "SnowLine" tool classifies guest requests phoned into
# the lift-line help desk. A team runs 5 canary requests, one per major
# request category, automatically on every single commit, finishing in
# under 10 seconds. Is this a "smoke_test" or a "real_eval"?
# ---------------------------------------------------------------------------
scenario_3_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 4 -- Oldfield Grain Exchange (golden-set versioning judgment)
# Oldfield's "GradeBot" tool assigns a commodity grade (No. 1 through
# No. 4) to grain samples. An analyst discovers that one existing
# golden-set case's expected grade was itself a data-entry error --
# entered as No. 2 when the physical sample was actually graded No. 3
# at the time -- and corrects that case's expected output to No. 3.
# Per this chapter's versioning discipline, does correcting an existing
# case's expected output require a new, named golden-set version?
# Answer "yes" or "no".
# ---------------------------------------------------------------------------
scenario_4_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 5 -- Thistledown Home Health (swappable interface vs. fixed
# infrastructure)
# Thistledown's "VisitLog" harness persists every eval run's score to an
# append-only history file, in a fixed record format (version label,
# timestamp, overall score). Per this chapter's runner design, should
# that history-log file format change depending on which model_fn is
# currently plugged into the harness (True), or does it stay fixed,
# shared infrastructure regardless of which model_fn is under test
# (False)?
# ---------------------------------------------------------------------------
scenario_5_answer = None  # TODO: True or False

# ---------------------------------------------------------------------------
# Scenario 6 -- Judgment -- Marchbanks Legal Aid Clinic
# Marchbanks' "IntakeSort" tool classifies incoming client intake forms
# by urgency. A team ran their 4-case smoke test this morning, it
# passed cleanly, and they conclude they're confident enough to roll a
# prompt change out to 100% of client intake traffic today, skipping
# the full golden-set eval because "the smoke test already told us
# it's fine." Per this chapter's smoke-test/real-eval distinction, is
# that reasoning sound? Answer "yes" or "no".
# ---------------------------------------------------------------------------
scenario_6_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 7 (production-gear) -- Corvid Bay Logistics
# Corvid Bay's "DockAssign" tool assigns an inbound truck to one of 5
# loading-dock zones, for one of 4 shift-time-of-day buckets (morning,
# midday, evening, overnight). For full combinatorial coverage (at
# least one golden-set case for every zone/shift combination), compute
# the MINIMUM number of golden-set cases needed.
# ---------------------------------------------------------------------------
scenario_7_answer = None  # TODO: int

# ---------------------------------------------------------------------------
# Scenario 8 (production-gear) -- Elmsworth Community College
# Elmsworth's "AdvisorNote" team is building their eval harness and
# wants to follow this chapter's six-step build method in the correct
# order. Given the four steps below out of order, put them back in the
# chapter's correct order (write the letters as a list, e.g.
# ["w", "x", "y", "z"]):
#   w. Persist every run's result, versioned and timestamped, not just
#      printed.
#   x. Curate a golden set from real traffic, not invented examples.
#   y. Build the runner with a swappable model interface.
#   z. Score deterministically wherever the structure allows.
# ---------------------------------------------------------------------------
scenario_8_order = []  # TODO: list of 4 letters in the correct order


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def score():
    results = []
    results.append(("Scenario 1 (Fairhaven Municipal Water Utility)", scenario_1_answer.strip().lower() == "redundant", 1))
    results.append(("Scenario 2 (Briarcliff Dental Group)", scenario_2_answer.strip().lower() == "non_deterministic", 1))
    results.append(("Scenario 3 (Kestrel Peak Ski Resort)", scenario_3_answer.strip().lower() == "smoke_test", 1))
    results.append(("Scenario 4 (Oldfield Grain Exchange)", scenario_4_answer.strip().lower() == "yes", 1))
    results.append(("Scenario 5 (Thistledown Home Health)", scenario_5_answer is False, 1))
    results.append(("Scenario 6 (Marchbanks Legal Aid Clinic, judgment)", scenario_6_answer.strip().lower() == "no", 1))
    results.append(("Scenario 7 (Corvid Bay Logistics)", scenario_7_answer == 20, 1))
    results.append(("Scenario 8 (Elmsworth Community College)", [x.strip().lower() for x in scenario_8_order] == ["x", "z", "y", "w"], 1))
    return results


def main():
    print("Chapter 5 Practice Bank -- Score Report")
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
