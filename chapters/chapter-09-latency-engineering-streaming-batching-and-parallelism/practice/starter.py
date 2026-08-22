"""
Chapter 9 Practice Bank: Latency Engineering: Streaming, Batching, and Parallelism

Eight short, independent scenarios, each its own fictional system -- none
of them Verdigris Health Systems/TriagePath (the lesson) or Ondermoor
Freight Exchange/LoadCast (the exercises) again. Each scenario is a few
sentences and one judgment call about this chapter's latency-engineering
discipline. The point isn't depth on one system -- it's speed and
accuracy across many different systems, the way triaging a real latency
complaint actually feels.

Fill in each TODO below, then run:

    python3 starter.py
"""

# ---------------------------------------------------------------------------
# Scenario 1 -- Nightjar Community Radio. "OnAirAssist" already streams its
# song-request replies token by token -- listeners see the first word
# almost instantly. They still complain the full playlist summary "takes
# forever" to finish appearing, even though the first word shows up fast.
# Is the real complaint a "ttft_problem" or a "ttlt_problem"?
# ---------------------------------------------------------------------------
scenario_1_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 2 -- Quillstone Architecture Studio. "SpecDraft" generates a
# full project spec as one big non-streamed block. Architects say the tool
# "hangs" for 6 seconds before anything shows, even though the whole
# response finishes only about a second after that. Would turning on
# streaming actually address this complaint? Answer "yes" or "no".
# ---------------------------------------------------------------------------
scenario_2_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 3 -- Basilwood Drone Surveys. "FlightLog" runs a two-step
# pipeline: step 1 stitches raw drone images into one composite; step 2
# detects anomalies by analyzing that composite image. Step 2 cannot start
# until step 1's actual stitched output exists. Classify this pair:
# "safe_to_parallelize" or "blocked_by_dependency"?
# ---------------------------------------------------------------------------
scenario_3_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 4 -- Larchmoor Craft Brewery. "BatchNotes" checks tank A's
# fermentation temperature log and tank B's fermentation temperature log
# -- two completely separate tanks, neither check needing the other's
# result. Classify this pair: "safe_to_parallelize" or
# "blocked_by_dependency"?
# ---------------------------------------------------------------------------
scenario_4_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 5 (judgment) -- Vulpine Wildlife Sanctuary. The team behind
# "VisitorKiosk" (an on-site touchscreen visitors use to ask live
# questions while standing in the sanctuary) proposes routing every kiosk
# question through an asynchronous batch API to save cost, even though the
# visitor is standing there waiting for an answer right now. Given this
# chapter's own batching discipline, is that a defensible choice for this
# specific, live, on-site use case? Answer "yes" or "no".
# ---------------------------------------------------------------------------
scenario_5_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 6 (production-gear) -- Innisfree Boatyard. "HullCheck" runs
# three genuinely sequential steps on one boat inspection: inspect_hull
# (2.0s), check_engine (1.5s), draft_estimate (1.0s) -- each step's output
# feeds the next. Use sequential_latency() below (already implemented) to
# compute the real total pipeline time.
# ---------------------------------------------------------------------------
def sequential_latency(step_seconds):
    return sum(step_seconds)


scenario_6_answer = None  # TODO: float, call sequential_latency([2.0, 1.5, 1.0])

# ---------------------------------------------------------------------------
# Scenario 7 (production-gear) -- Halloway Waterworks Cooperative.
# "LeakWatch" reads two genuinely independent sensor feeds -- tank A's
# leak sensor (0.7s to read) and tank B's leak sensor (1.3s to read),
# neither needing the other's result. Use parallel_latency() and
# sequential_latency() below (already implemented) to compute how much
# real wall-clock time running them in parallel saves versus running them
# one after another.
# ---------------------------------------------------------------------------
def parallel_latency(step_seconds):
    return max(step_seconds)


scenario_7_answer = None  # TODO: float, serial time minus parallel time for [0.7, 1.3]

# ---------------------------------------------------------------------------
# Scenario 8 (production-gear) -- Tanglewild Dry Cleaners. Put these four
# steps of this chapter's latency-engineering method back into the correct
# order (write the letters as a list, e.g. ["p", "q", "r", "s"]):
#   p. Stream the response if the real complaint is about perceived
#      responsiveness (a TTFT problem).
#   q. Map the pipeline's real data dependencies before reaching for
#      parallelism.
#   r. Measure time-to-first-token and time-to-last-token separately,
#      from real requests, before choosing a fix.
#   s. Re-measure both numbers after each change to confirm it actually
#      helped.
# ---------------------------------------------------------------------------
scenario_8_order = []  # TODO: list of 4 letters in the correct order


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def score():
    results = []
    results.append(("Scenario 1 (Nightjar Community Radio)", scenario_1_answer.strip().lower() == "ttlt_problem", 1))
    results.append(("Scenario 2 (Quillstone Architecture Studio)", scenario_2_answer.strip().lower() == "yes", 1))
    results.append(("Scenario 3 (Basilwood Drone Surveys)", scenario_3_answer.strip().lower() == "blocked_by_dependency", 1))
    results.append(("Scenario 4 (Larchmoor Craft Brewery)", scenario_4_answer.strip().lower() == "safe_to_parallelize", 1))
    results.append(("Scenario 5 (Vulpine Wildlife Sanctuary, judgment)", scenario_5_answer.strip().lower() == "no", 1))
    expected_6 = sequential_latency([2.0, 1.5, 1.0])
    results.append(("Scenario 6 (Innisfree Boatyard)", scenario_6_answer is not None and abs(scenario_6_answer - expected_6) < 1e-9, 1))
    expected_7 = sequential_latency([0.7, 1.3]) - parallel_latency([0.7, 1.3])
    results.append(("Scenario 7 (Halloway Waterworks Cooperative)", scenario_7_answer is not None and abs(scenario_7_answer - expected_7) < 1e-9, 1))
    results.append(("Scenario 8 (Tanglewild Dry Cleaners)", [x.strip().lower() for x in scenario_8_order] == ["r", "q", "p", "s"], 1))
    return results


def main():
    print("Chapter 9 Practice Bank -- Score Report")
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
