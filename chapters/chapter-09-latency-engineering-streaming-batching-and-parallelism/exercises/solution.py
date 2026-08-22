"""
Chapter 9 Exercises: Latency Engineering: Streaming, Batching, and Parallelism (SOLUTION)

Scenario for these exercises (deliberately different from the lesson's
Verdigris Health Systems/TriagePath hook, so you apply the discipline
fresh, not just recall the lesson's answers):

    Ondermoor Freight Exchange is a fictional freight-matching broker.
    Its dispatcher tool "LoadCast" matches an available truck to an open
    load, prices the match, and drafts a confirmation message -- three
    steps, run one after another because each needs the previous step's
    real output. Dispatchers say it "feels slow" during peak hours, but
    nobody has measured which of this chapter's latency numbers is
    actually the problem yet.

Fill in every TODO below, then run this file:

    python3 starter.py

to see your score. Compare against solution.py for reference answers.
"""

# ---------------------------------------------------------------------------
# Exercise 1 -- TTFT-vs-TTLT classification. For each symptom below, decide
# whether the real complaint is a "ttft_problem" (nothing appears for a
# while, even though the eventual full result isn't that much later) or a
# "ttlt_problem" (the total time to finish the whole response is what's
# actually too long).
# ---------------------------------------------------------------------------
EXERCISE_1_SYMPTOMS = {
    "symptom_blank_screen": "Dispatchers stare at a blank screen for several seconds before anything appears, even though the full match result arrives only slightly after that first content shows up.",
    "symptom_slow_multistep": "The three-step match-then-price-then-confirm pipeline simply takes a long time end to end, no matter how quickly the first word of the confirmation appears.",
    "symptom_no_visible_progress": "The confirmation message shows nothing at all until the entire multi-load summary is fully generated, several seconds in.",
    "symptom_long_trickle": "Once the response starts appearing, it keeps trickling in for almost a minute before the complete manifest is ready.",
}

# TODO 1: fill in "ttft_problem" or "ttlt_problem" for each symptom.
exercise_1_answers = {
    "symptom_blank_screen": "ttft_problem",
    "symptom_slow_multistep": "ttlt_problem",
    "symptom_no_visible_progress": "ttft_problem",
    "symptom_long_trickle": "ttlt_problem",
}

# ---------------------------------------------------------------------------
# Exercise 2 -- Streaming-applicability classification. For each scenario
# below, decide whether turning on streaming would actually address the
# stated complaint ("stream_helps") or would leave the real complaint
# unchanged ("stream_does_not_help").
# ---------------------------------------------------------------------------
EXERCISE_2_SCENARIOS = {
    "scenario_dispatcher_chat": "A dispatcher live-chatting with LoadCast complains the screen stays blank for the first several seconds of every reply.",
    "scenario_nightly_report": "An overnight batch job summarizes every completed load from the day into one report nobody reads until the next morning.",
    "scenario_total_completion_slow": "Dispatchers don't mind the first word appearing quickly -- their complaint is that the full multi-paragraph load manifest still takes 45 seconds to finish generating, no matter what.",
    "scenario_confirmation_freeze": "Dispatchers say LoadCast 'feels frozen' right after they hit submit, even though the whole confirmation actually finishes generating in under two seconds total.",
}

# TODO 2: fill in "stream_helps" or "stream_does_not_help" for each scenario.
exercise_2_answers = {
    "scenario_dispatcher_chat": "stream_helps",
    "scenario_nightly_report": "stream_does_not_help",
    "scenario_total_completion_slow": "stream_does_not_help",
    "scenario_confirmation_freeze": "stream_helps",
}

# ---------------------------------------------------------------------------
# Exercise 3 -- Parallelism-safety classification. For each step pair
# below, decide "safe_to_parallelize" (the two things genuinely don't need
# each other's output) or "blocked_by_dependency" (one needs the other's
# real output first, so no amount of concurrency helps).
# ---------------------------------------------------------------------------
EXERCISE_3_PAIRS = {
    "pair_price_after_match": "Step 'price the matched load' needs the specific truck-and-load pair that 'match load to truck' just produced.",
    "pair_two_independent_lookups": "Step A: look up truck A's current location. Step B: look up truck B's current location. Neither needs the other's result.",
    "pair_confirm_after_price": "Step 'draft the confirmation message' needs the final price that 'price the matched load' just calculated.",
    "pair_two_different_dispatchers": "Two different dispatchers each requesting a completely separate load match at the same time.",
}

# TODO 3: fill in "safe_to_parallelize" or "blocked_by_dependency" for each pair.
exercise_3_answers = {
    "pair_price_after_match": "blocked_by_dependency",
    "pair_two_independent_lookups": "safe_to_parallelize",
    "pair_confirm_after_price": "blocked_by_dependency",
    "pair_two_different_dispatchers": "safe_to_parallelize",
}

# ---------------------------------------------------------------------------
# Exercise 4 (production-gear) -- Sequential pipeline latency arithmetic.
# Use sequential_latency() below (already implemented) to compute
# LoadCast's real end-to-end pipeline time: match_load takes 1.8 seconds,
# price_load takes 1.2 seconds, and draft_confirmation takes 2.4 seconds --
# genuinely sequential, since each step needs the previous step's output.
# ---------------------------------------------------------------------------
def sequential_latency(step_seconds):
    """Total wall-clock time for steps that must run in order."""
    return sum(step_seconds)


# TODO 4: call sequential_latency() with [1.8, 1.2, 2.4] and assign the result.
exercise_4_total_latency = sequential_latency([1.8, 1.2, 2.4])

# ---------------------------------------------------------------------------
# Exercise 5 (production-gear) -- Parallel-vs-serial arithmetic. LoadCast's
# two independent truck-location lookups (genuinely independent -- neither
# needs the other's result) take 0.9 seconds and 1.1 seconds. Use
# parallel_latency() and sequential_latency() (already implemented) to
# compute how much wall-clock time running them in parallel saves versus
# running them one after another.
# ---------------------------------------------------------------------------
def parallel_latency(step_seconds):
    """Total wall-clock time for genuinely independent steps run concurrently
    -- bounded by the slowest one, not the sum of all of them."""
    return max(step_seconds)


# TODO 5: compute serial time minus parallel time for [0.9, 1.1] and assign
# the result (the real time saved by parallelizing these two lookups).
exercise_5_time_saved = sequential_latency([0.9, 1.1]) - parallel_latency([0.9, 1.1])

# ---------------------------------------------------------------------------
# Exercise 6 (production-gear) -- Perceived-latency threshold arithmetic.
# Use classify_perceived_latency() below (already implemented, using this
# chapter's cited response-time research) to classify a measured
# time-to-first-token of 11.5 seconds, captured from LoadCast during peak
# dispatcher load before any fix was applied.
# ---------------------------------------------------------------------------
def classify_perceived_latency(ttft_seconds):
    """Classifies a measured TTFT against the three response-time limits
    this chapter cites: <=0.1s instantaneous, <=1.0s uninterrupted
    thought flow, <=10.0s noticed but tolerated, >10.0s attention lost
    (a visible progress indicator becomes necessary)."""
    if ttft_seconds <= 0.1:
        return "instantaneous"
    if ttft_seconds <= 1.0:
        return "uninterrupted_flow"
    if ttft_seconds <= 10.0:
        return "tolerated_but_noticed"
    return "attention_lost"


# TODO 6: call classify_perceived_latency() with 11.5 and assign the result.
exercise_6_classification = classify_perceived_latency(11.5)

# ---------------------------------------------------------------------------
# Exercise 7 (production-gear) -- Batching-window wait arithmetic. Use
# batch_added_wait() below (already implemented) to compute the extra wait
# a request pays when it arrives mid-window under LoadCast's serving-layer
# batching: a 200ms batch window, and a request that arrives 140ms after
# the last batch's cutoff (so it must wait for the *next* window to close
# before being processed, even though its own processing only takes 50ms).
# ---------------------------------------------------------------------------
def batch_added_wait(window_ms, elapsed_since_last_batch_ms):
    """How long a request must wait for the next batch window to close,
    on top of its own real processing time."""
    return window_ms - elapsed_since_last_batch_ms


# TODO 7: call batch_added_wait() with window_ms=200 and
# elapsed_since_last_batch_ms=140, and assign the result.
exercise_7_added_wait_ms = batch_added_wait(200, 140)

# ---------------------------------------------------------------------------
# Exercise 8 (production-gear) -- Method ordering. Given the four steps
# below out of order, put them back in this chapter's correct order
# (write the letters as a list, e.g. ["b", "a", "d", "c"]).
#   a. Map the pipeline's real data dependencies before reaching for
#      parallelism.
#   b. Measure time-to-first-token and time-to-last-token separately,
#      from real requests, before choosing a fix.
#   c. Re-measure both numbers after each change to confirm it actually
#      helped.
#   d. Stream the response if the real complaint is about perceived
#      responsiveness (a TTFT problem).
# ---------------------------------------------------------------------------
exercise_8_order = ["b", "a", "d", "c"]


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def score_exercise_1():
    key = {
        "symptom_blank_screen": "ttft_problem",
        "symptom_slow_multistep": "ttlt_problem",
        "symptom_no_visible_progress": "ttft_problem",
        "symptom_long_trickle": "ttlt_problem",
    }
    correct = sum(
        1 for k, v in key.items()
        if exercise_1_answers.get(k, "").strip().lower() == v
    )
    return correct, len(key)


def score_exercise_2():
    key = {
        "scenario_dispatcher_chat": "stream_helps",
        "scenario_nightly_report": "stream_does_not_help",
        "scenario_total_completion_slow": "stream_does_not_help",
        "scenario_confirmation_freeze": "stream_helps",
    }
    correct = sum(
        1 for k, v in key.items()
        if exercise_2_answers.get(k, "").strip().lower() == v
    )
    return correct, len(key)


def score_exercise_3():
    key = {
        "pair_price_after_match": "blocked_by_dependency",
        "pair_two_independent_lookups": "safe_to_parallelize",
        "pair_confirm_after_price": "blocked_by_dependency",
        "pair_two_different_dispatchers": "safe_to_parallelize",
    }
    correct = sum(
        1 for k, v in key.items()
        if exercise_3_answers.get(k, "").strip().lower() == v
    )
    return correct, len(key)


def score_exercise_4():
    expected = sequential_latency([1.8, 1.2, 2.4])
    correct = (
        exercise_4_total_latency is not None
        and abs(exercise_4_total_latency - expected) < 1e-9
    )
    return int(correct), 1


def score_exercise_5():
    expected = sequential_latency([0.9, 1.1]) - parallel_latency([0.9, 1.1])
    correct = (
        exercise_5_time_saved is not None
        and abs(exercise_5_time_saved - expected) < 1e-9
    )
    return int(correct), 1


def score_exercise_6():
    expected = classify_perceived_latency(11.5)
    correct = (
        exercise_6_classification is not None
        and str(exercise_6_classification).strip().lower() == expected
    )
    return int(correct), 1


def score_exercise_7():
    expected = batch_added_wait(200, 140)
    correct = (
        exercise_7_added_wait_ms is not None
        and abs(exercise_7_added_wait_ms - expected) < 1e-9
    )
    return int(correct), 1


def score_exercise_8():
    key = ["b", "a", "d", "c"]
    correct = 1 if [x.strip().lower() for x in exercise_8_order] == key else 0
    return correct, 1


def main():
    exercises = [
        ("Exercise 1 -- TTFT-vs-TTLT classification", score_exercise_1),
        ("Exercise 2 -- streaming-applicability classification", score_exercise_2),
        ("Exercise 3 -- parallelism-safety classification", score_exercise_3),
        ("Exercise 4 -- sequential pipeline latency arithmetic", score_exercise_4),
        ("Exercise 5 -- parallel-vs-serial arithmetic", score_exercise_5),
        ("Exercise 6 -- perceived-latency threshold arithmetic", score_exercise_6),
        ("Exercise 7 -- batching-window wait arithmetic", score_exercise_7),
        ("Exercise 8 -- method ordering", score_exercise_8),
    ]

    total_correct = 0
    total_possible = 0
    print("Chapter 9 Exercises -- Score Report")
    print("=" * 60)
    for label, fn in exercises:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    if total_possible and total_correct == total_possible:
        print("Perfect score -- LoadCast's latency diagnosis is fully reasoned through.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
