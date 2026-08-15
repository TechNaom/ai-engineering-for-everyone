"""
Chapter 1 Project (L1 Guided): Diagnose BillBuddy's Stack Gaps -- REFERENCE SOLUTION

See starter.py for the full system description and task instructions.
This is ONE valid, complete diagnosis -- not the only correct wording,
since this project is intentionally open-ended. Use it to check your
reasoning's completeness and rigor, not to match text exactly.
"""

STACK_LAYERS = {
    "L1": "Prompt / Interface",
    "L2": "Evaluation",
    "L3": "Cost / Latency",
    "L4": "Reliability",
    "L5": "Deployment",
    "L6": "Observability",
}

DIAGNOSIS = {
    "fact_1_prompt_editing": {
        "layer": "L1",
        "evidence": (
            "The prompt is a single hardcoded string in app.py, edited "
            "directly by one engineer with no review step and no record "
            "of what any prior version said."
        ),
        "fix": (
            "Move the prompt into a versioned template file tracked in "
            "source control, and require a reviewed pull request for any "
            "change before it can be deployed."
        ),
    },
    "fact_2_testing_process": {
        "layer": "L2",
        "evidence": (
            "The only pre-ship check is the engineer reading 2-3 "
            "self-written questions and judging the output by eye, with "
            "no fixed, representative set of real resident questions."
        ),
        "fix": (
            "Build a golden set of 30-50 real, representative resident "
            "questions (billing disputes, payment plans, meter reading "
            "questions) with expected-answer criteria, and run every "
            "prompt change against the full set before it ships."
        ),
    },
    "fact_3_cost_measurement": {
        "layer": "L3",
        "evidence": (
            "Every question triggers a fresh paid model call, including "
            "exact duplicate double-submissions from a slow button, and "
            "nobody has ever measured the per-answer cost."
        ),
        "fix": (
            "Add a short-window de-duplication check that skips a fresh "
            "model call for an identical repeat question from the same "
            "session, and instrument per-request cost so there's a real "
            "baseline to compare future changes against."
        ),
    },
    "fact_4_error_handling": {
        "layer": "L4",
        "evidence": (
            "A model API error (timeout, rate limit, content filter) "
            "surfaces as a raw technical error message directly to the "
            "resident, with no retry and no friendlier fallback."
        ),
        "fix": (
            "Add a bounded retry with backoff for transient failures, and "
            "a friendly fallback message (e.g. 'try again in a moment, or "
            "call support') for anything that still fails after retrying, "
            "instead of a raw error string."
        ),
    },
    "fact_5_rollout": {
        "layer": "L5",
        "evidence": (
            "A prompt change goes live to every resident the instant it's "
            "redeployed, with no smaller-traffic exposure step and no "
            "record of which version was live at any point in time."
        ),
        "fix": (
            "Keep the active prompt version in a config value (not "
            "hardcoded), ship changes behind a small-percentage canary "
            "first, and compare a real metric (e.g. golden-set pass rate) "
            "before expanding to 100%."
        ),
    },
    "fact_6_logging": {
        "layer": "L6",
        "evidence": (
            "The only record of a request is a generic web-server access "
            "log with no prompt version, cost, latency, question, or "
            "answer captured anywhere."
        ),
        "fix": (
            "Add structured per-request logging capturing prompt version, "
            "token count, cost, latency, and the question/answer pair "
            "(with any necessary redaction), and wire a real-time monitor "
            "on at least error rate and cost-per-request."
        ),
    },
}

# Prioritization reasoning: Evaluation (L2) first, because without it no
# other fix can be verified safe before shipping -- it's the gate every
# other layer's changes should pass through. Observability (L6) second,
# because it's the cheapest way to see the current, real scope of every
# other gap (cost, error rate, rollout blast radius) instead of guessing.
# Reliability (L4) third, since it's a direct, visible resident-facing
# failure (a raw error message) with a well-understood fix. Prompt/
# Interface (L1) fourth, since versioning unblocks safer iteration on
# everything else. Cost/Latency (L3) fifth -- real but not urgent at
# today's stated volume. Deployment (L5) last -- valuable, but has the
# least effect until Evaluation and Observability exist to make a canary
# meaningful to compare against.
PRIORITIZED_ORDER = ["L2", "L6", "L4", "L1", "L3", "L5"]

JUSTIFICATION = (
    "Evaluation comes first because it's the gate that makes every other "
    "fix verifiably safe to ship, and observability comes second because "
    "it's the fastest way to see the real, current scope of every "
    "remaining gap instead of guessing. Reliability follows because it is "
    "a visible resident-facing failure today. Deployment is prioritized "
    "last because a staged rollout is far less valuable until evaluation "
    "and observability exist to give the canary something real to compare "
    "against."
)


# ===========================================================================
# Structural self-check -- identical to starter.py.
# ===========================================================================

def check_diagnosis():
    errors = []
    expected_facts = {
        "fact_1_prompt_editing", "fact_2_testing_process",
        "fact_3_cost_measurement", "fact_4_error_handling",
        "fact_5_rollout", "fact_6_logging",
    }
    given_facts = set(DIAGNOSIS.keys())
    if given_facts != expected_facts:
        errors.append(f"DIAGNOSIS must have exactly these keys: {sorted(expected_facts)}")

    layers_used = []
    for fact, entry in DIAGNOSIS.items():
        layer = entry.get("layer", "")
        evidence = entry.get("evidence", "")
        fix = entry.get("fix", "")
        if layer not in STACK_LAYERS:
            errors.append(f"{fact}: 'layer' must be one of {list(STACK_LAYERS)}, got {layer!r}")
        else:
            layers_used.append(layer)
        if len(evidence.strip()) < 10:
            errors.append(f"{fact}: 'evidence' is missing or too short")
        if len(fix.strip()) < 15:
            errors.append(f"{fact}: 'fix' is missing or too short (needs a real, concrete change)")

    if len(set(layers_used)) != 6:
        errors.append(
            f"Expected all 6 distinct stack layers to be used across the 6 facts, "
            f"got {len(set(layers_used))} distinct layers -- each fact maps to a "
            f"DIFFERENT layer in this scenario."
        )

    return errors


def check_priority():
    errors = []
    expected = set(STACK_LAYERS.keys())
    given = set(PRIORITIZED_ORDER)
    if given != expected or len(PRIORITIZED_ORDER) != 6:
        errors.append(
            f"PRIORITIZED_ORDER must contain each of {sorted(expected)} exactly once, "
            f"got {PRIORITIZED_ORDER}"
        )
    if len(JUSTIFICATION.strip()) < 40:
        errors.append("JUSTIFICATION should be a real 2-4 sentence explanation (40+ characters)")
    return errors


def main():
    print("Chapter 1 Project -- Structural Self-Check (reference solution)")
    print("=" * 60)

    diag_errors = check_diagnosis()
    pri_errors = check_priority()
    all_errors = diag_errors + pri_errors

    if not all_errors:
        print("PASS -- diagnosis is complete, well-formed, and covers all 6 layers.")
    else:
        print(f"{len(all_errors)} issue(s) found:")
        for e in all_errors:
            print(f"  - {e}")


if __name__ == "__main__":
    main()
