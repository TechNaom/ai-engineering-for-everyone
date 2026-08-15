"""
Chapter 2 Practice Bank: System Design for LLM-Powered Features

Eight short, independent scenarios, each its own fictional system --
none of them Thornwell Brokerage/PortfolioPilot or Driftwood
Grocers/SubSwap again. Each scenario is a few sentences and one design
judgment. The point isn't depth on one system (that's what the
exercises did) -- it's speed and accuracy across many different
systems, the way a real design review actually feels.

Fill in each TODO, then run:

    python3 starter.py

to see your score. Compare against solution.py for reference answers.
"""

# ---------------------------------------------------------------------------
# Scenario 1 -- Ashford Parcel (request path)
# A driver-facing internal app needs a one-word ETA update in under a
# second while the driver is parked outside a delivery stop, computed
# from live GPS and traffic data that's already cached and refreshed
# every 10 seconds. What request path fits: "sync", "async", or
# "streaming"?
# ---------------------------------------------------------------------------
scenario_1_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 2 -- Bellwood Health Clinic (determinism)
# An intake assistant needs to confirm the next available appointment
# slot by checking the clinic's scheduling system. Should that subtask
# be handled by deterministic code, or is it genuinely the model's job?
# Answer "code" or "model".
# ---------------------------------------------------------------------------
scenario_2_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 3 -- Cranmoor Legal Aid (architecture decision)
# A public-facing Q&A tool must answer eligibility questions by citing
# the exact section of a 3,000-page legal-aid handbook that's updated
# monthly. Which architecture fits best: "prompt", "rag", "fine-tune",
# or "agent"?
# ---------------------------------------------------------------------------
scenario_3_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 4 -- Windmere Retail (architecture decision)
# Windmere wants the smallest, cheapest possible model to reliably
# rewrite every product description into their exact "friendly and
# concise" brand voice, at huge volume -- and plain prompting alone
# hasn't held the format consistently across thousands of trials. Which
# architecture fits best: "prompt", "rag", "fine-tune", or "agent"?
# ---------------------------------------------------------------------------
scenario_4_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 5 -- Judgment -- Oakstead Credit Union
# A team says: "let's stream every response by default, since streaming
# can only help." Per this chapter's own discussion of streaming's
# trade-offs, is that reasoning sound? Answer "yes" or "no".
# ---------------------------------------------------------------------------
scenario_5_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 6 -- Judgment -- Pinehaven Telecom (prioritization)
# Two real, unequal gaps, only one fixable before next week's launch:
# (a) an agentic account-changes assistant with no bounded autonomy and
# no human-confirmation step before executing a plan change, or (b) no
# golden set yet for a read-only FAQ-answering prompt change. Which is
# the higher-priority fix? Answer "a" or "b".
# ---------------------------------------------------------------------------
scenario_6_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 7 (production-gear) -- Rosewick Manufacturing
# A defect-report summarizer has four candidate first investments.
# Which ONE most directly closes a Reliability gap in the request path:
# (a) a bigger model, (b) a secondary model provider behind a circuit
# breaker, (c) a UI redesign, (d) a faster developer laptop?
# ---------------------------------------------------------------------------
scenario_7_answer = ""  # TODO: "a", "b", "c", or "d"

# ---------------------------------------------------------------------------
# Scenario 8 (production-gear) -- Talbridge University
# An academic-advising chatbot both fetches a student's real GPA/credits
# (fine) AND, unprompted, decides across an unknown number of steps
# whether to autonomously drop or add courses on the student's behalf,
# with no human confirmation step before it executes. Is this
# architecture over-scoped for what the task needs, or under-scoped?
# Answer "overscoped" or "underscoped".
# ---------------------------------------------------------------------------
scenario_8_answer = ""  # TODO


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def score():
    results = []
    results.append(("Scenario 1 (Ashford Parcel)", scenario_1_answer.strip().lower() == "sync", 1))
    results.append(("Scenario 2 (Bellwood Health Clinic)", scenario_2_answer.strip().lower() == "code", 1))
    results.append(("Scenario 3 (Cranmoor Legal Aid)", scenario_3_answer.strip().lower() == "rag", 1))
    results.append(("Scenario 4 (Windmere Retail)", scenario_4_answer.strip().lower() == "fine-tune", 1))
    results.append(("Scenario 5 (Oakstead Credit Union, judgment)", scenario_5_answer.strip().lower() == "no", 1))
    results.append(("Scenario 6 (Pinehaven Telecom, judgment)", scenario_6_answer.strip().lower() == "a", 1))
    results.append(("Scenario 7 (Rosewick Manufacturing)", scenario_7_answer.strip().lower() == "b", 1))
    results.append(("Scenario 8 (Talbridge University)", scenario_8_answer.strip().lower() == "overscoped", 1))
    return results


def main():
    print("Chapter 2 Practice Bank -- Score Report")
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
