"""
Chapter 9 Project: Diagnose and Fix Girandole Regional EMS Network's Latency Problem (SOLUTION)

See README.md for the full scenario. Fill in every TODO below, then run:

    python3 starter.py

to see a structural self-check. This checks completeness and the facts
about DispatchAssist's fixture data and incident history that have one
objectively correct answer (the same way Chapter 8's project checked its
cost arithmetic and incident classifications) -- it does not grade the
open-ended reasoning prose in Parts 1 and 4. Compare your full response
against solution.py, then self-grade against RUBRIC.md.
"""

# ---------------------------------------------------------------------------
# Part 1 -- Latency-fix plan design. DispatchAssist has three components.
# For each, choose a fix_type ("stream_final_output", "parallelize", or
# "async_batch") and give a real reason (20+ characters) naming what makes
# that component the kind of component it is.
# ---------------------------------------------------------------------------
DISPATCHASSIST_COMPONENTS = {
    "sequential_dispatch_chain": "A four-step chain -- extract symptoms, classify severity from those symptoms, recommend a unit type from the severity, draft the dispatch note from both -- where every step needs the previous step's real output. Dispatchers currently see nothing on screen until all four steps and the full note finish.",
    "independent_location_lookups": "Two genuinely independent lookups that run for every dispatch -- nearest available ambulance location, and nearest hospital ER capacity -- neither needing the other's result.",
    "nightly_incident_report": "A once-a-day job that summarizes every dispatch from the last 24 hours into one report, read by a shift supervisor the next morning, with no live user waiting on it.",
}

# TODO 1: fill in fix_type and reasoning for each component.
latency_fix_plan = {
    "sequential_dispatch_chain": {
        "fix_type": "stream_final_output",
        "reasoning": "Each step needs the previous step's real output, so the true 3.8s total cannot shrink -- streaming the final draft step at least shows the first word under a second in, fixing perceived responsiveness without touching total time.",
    },
    "independent_location_lookups": {
        "fix_type": "parallelize",
        "reasoning": "Neither lookup needs the other's result, so running them concurrently is a genuine, safe win that actually reduces real wall-clock time, not just perceived time.",
    },
    "nightly_incident_report": {
        "fix_type": "async_batch",
        "reasoning": "No live user is waiting on this report -- it is read hours later, so an asynchronous batch job is the right, deadline-tolerant lever and neither streaming nor parallelism is the relevant concern here.",
    },
}

# ---------------------------------------------------------------------------
# Part 2 -- Latency computation. Use sequential_latency() and
# parallel_latency() (both already implemented) to compute DispatchAssist's
# real measured numbers: the four-step chain's total time (extract=1.0s,
# classify=0.8s, recommend=0.6s, draft=1.4s -- genuinely sequential), and
# how much wall-clock time the two independent lookups save by running in
# parallel instead of serially (ambulance_lookup=0.5s,
# er_capacity_lookup=0.9s -- genuinely independent).
# ---------------------------------------------------------------------------
CHAIN_STEP_SECONDS = [1.0, 0.8, 0.6, 1.4]
LOOKUP_SECONDS = [0.5, 0.9]


def sequential_latency(step_seconds):
    return sum(step_seconds)


def parallel_latency(step_seconds):
    return max(step_seconds)


# TODO 2a: call sequential_latency() with CHAIN_STEP_SECONDS. Assign the
# result (the real total chain time -- this number cannot be shrunk by
# parallelism, since the steps are genuinely dependent).
chain_total_latency = sequential_latency(CHAIN_STEP_SECONDS)

# TODO 2b: compute how much time the two lookups save running in parallel
# instead of serially: sequential_latency(LOOKUP_SECONDS) minus
# parallel_latency(LOOKUP_SECONDS). Assign the result.
lookup_parallel_savings = sequential_latency(LOOKUP_SECONDS) - parallel_latency(LOOKUP_SECONDS)

# TODO 2c: a real, descriptive finding (20+ characters) explaining what
# the two numbers show -- which one parallelism can and can't touch, and
# why.
latency_finding = "The 3.8s chain total is fixed by real dependencies and cannot be parallelized away; the 0.5s lookup savings is a genuine parallelism win because those two steps are actually independent."

# ---------------------------------------------------------------------------
# Part 3 -- Streaming decision. Use decide_streaming() (already
# implemented) against DispatchAssist's real pipeline features to
# determine whether streaming the final step's output would help.
# ---------------------------------------------------------------------------
DISPATCH_CHAIN_FEATURES = {"shows_nothing_until_done": True, "total_latency_seconds": 3.8}


def decide_streaming(pipeline_features):
    if pipeline_features["shows_nothing_until_done"] and pipeline_features["total_latency_seconds"] > 1.0:
        return "stream_final_output"
    return "no_streaming_benefit"


# TODO 3: assign the streaming decision string for DISPATCH_CHAIN_FEATURES.
streaming_decision = decide_streaming(DISPATCH_CHAIN_FEATURES)

# ---------------------------------------------------------------------------
# Part 4 -- Parallelism-investment judgment. The four-step dispatch chain
# (extract, classify, recommend, draft) is genuinely sequential -- each
# step requires the previous step's real output, confirmed in Part 1 and
# Part 2. Given that, is investing engineering time in adding more
# concurrent workers to try to speed up that specific four-step chain
# actually a good idea? Answer True (yes, add workers to the chain) or
# False (no, the chain's own dependencies make that a wasted investment),
# and give a real reason (20+ characters).
# ---------------------------------------------------------------------------
should_parallelize_chain = False
chain_parallelism_reasoning = "Each of the four steps requires the previous step's real output, so no amount of added concurrency shortens a single dispatch's own chain -- that engineering time is better spent on streaming or shrinking each step's own work."

# ---------------------------------------------------------------------------
# Part 5 -- Incident classification. Classify each of DispatchAssist's
# real historical incidents below as one of: "streaming_correctly_applied",
# "parallelism_correctly_applied", "parallelism_misapplied_to_dependency",
# or "batching_misapplied_to_live_work".
# ---------------------------------------------------------------------------
INCIDENTS = {
    "incident_1": "Engineering streamed the dispatch chain's final drafting step token-by-token. Dispatchers now see the first word of the note in under a second, even though the full four-step chain still takes 3.8 seconds end to end.",
    "incident_2": "Engineering ran the ambulance-location lookup and the ER-capacity lookup concurrently instead of one after another, since neither needs the other's result. Total lookup time dropped from 1.4 seconds to 0.9 seconds with no change in correctness.",
    "incident_3": "A different engineer added six more worker threads specifically hoping to speed up the extract-classify-recommend-draft chain for a single dispatch. Per-dispatch chain time stayed at 3.8 seconds, because each of the four steps still had to wait for the previous step's real output no matter how many workers were available.",
    "incident_4": "The nightly incident report -- read once the next morning, with no live user waiting -- was rebuilt as a synchronous, real-time call that engineering was pressured to make finish in under a second, burning weeks of optimization effort on a deadline that never actually existed for that report.",
}

# TODO 5: classify each incident above.
incident_classifications = {
    "incident_1": "streaming_correctly_applied",
    "incident_2": "parallelism_correctly_applied",
    "incident_3": "parallelism_misapplied_to_dependency",
    "incident_4": "batching_misapplied_to_live_work",
}


# ===========================================================================
# Structural self-check -- do not need to edit anything below this line.
# ===========================================================================

VALID_FIX_TYPES = {"stream_final_output", "parallelize", "async_batch"}
CORRECT_FIX_TYPES = {
    "sequential_dispatch_chain": "stream_final_output",
    "independent_location_lookups": "parallelize",
    "nightly_incident_report": "async_batch",
}

VALID_INCIDENT_TYPES = {
    "streaming_correctly_applied", "parallelism_correctly_applied",
    "parallelism_misapplied_to_dependency", "batching_misapplied_to_live_work",
}
CORRECT_INCIDENT_ANSWERS = {
    "incident_1": "streaming_correctly_applied",
    "incident_2": "parallelism_correctly_applied",
    "incident_3": "parallelism_misapplied_to_dependency",
    "incident_4": "batching_misapplied_to_live_work",
}


def check():
    checks = []

    plan_complete = all(
        latency_fix_plan.get(c, {}).get("fix_type") in VALID_FIX_TYPES
        and len(str(latency_fix_plan.get(c, {}).get("reasoning", "")).strip()) >= 20
        for c in DISPATCHASSIST_COMPONENTS
    )
    checks.append((
        "All 3 components have a valid fix_type and real reasoning (20+ chars)",
        plan_complete,
    ))
    plan_correct = all(
        latency_fix_plan.get(c, {}).get("fix_type") == v
        for c, v in CORRECT_FIX_TYPES.items()
    )
    checks.append((
        "All 3 fix types correctly assigned (architecture check)",
        plan_correct,
    ))

    expected_chain = sequential_latency(CHAIN_STEP_SECONDS)
    checks.append((
        "chain_total_latency correctly computed",
        chain_total_latency is not None and abs(chain_total_latency - expected_chain) < 1e-9,
    ))
    expected_savings = sequential_latency(LOOKUP_SECONDS) - parallel_latency(LOOKUP_SECONDS)
    checks.append((
        "lookup_parallel_savings correctly computed",
        lookup_parallel_savings is not None and abs(lookup_parallel_savings - expected_savings) < 1e-9,
    ))
    checks.append((
        "latency_finding is a real, descriptive note (20+ chars), not a placeholder",
        len(latency_finding.strip()) >= 20,
    ))

    expected_streaming = decide_streaming(DISPATCH_CHAIN_FEATURES)
    checks.append((
        "streaming_decision correctly computed",
        streaming_decision == expected_streaming,
    ))

    checks.append((
        "should_parallelize_chain is correctly False for this genuinely sequential chain",
        should_parallelize_chain is False,
    ))
    checks.append((
        "chain_parallelism_reasoning is a real, descriptive note (20+ chars), not a placeholder",
        len(chain_parallelism_reasoning.strip()) >= 20,
    ))

    incidents_all_classified = all(
        incident_classifications.get(k, "").strip().lower() in VALID_INCIDENT_TYPES
        for k in INCIDENTS
    )
    checks.append((
        "All 4 incidents classified with a valid category",
        incidents_all_classified,
    ))
    incidents_correct = all(
        incident_classifications.get(k, "").strip().lower() == v
        for k, v in CORRECT_INCIDENT_ANSWERS.items()
    )
    checks.append((
        "All 4 incidents correctly classified (architecture check)",
        incidents_correct,
    ))

    return checks


def main():
    print("DispatchAssist Latency-Engineering Diagnosis -- Structural Self-Check")
    print("=" * 60)
    checks = check()
    passed = 0
    for label, ok in checks:
        mark = "PASS" if ok else "FAIL"
        print(f"[{mark}] {label}")
        passed += int(ok)
    print("=" * 60)
    print(f"{passed}/{len(checks)} structural checks passed.")
    if passed == len(checks):
        print(
            "Structure is complete. This does NOT mean your reasoning is "
            "as strong as it could be -- compare against solution.py and "
            "self-grade with RUBRIC.md."
        )
    else:
        print("Fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
