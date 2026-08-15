"""
Chapter 1 Project (L1 Guided): Diagnose BillBuddy's Stack Gaps

This is the course's first project -- a real, gradeable L1 Guided
project, not a preview. See README.md and RUBRIC.md for full context
and grading criteria.

THE SYSTEM
----------
Alderwood Utilities is a fictional municipal water utility. Its
customer-service team fields billing questions, so an engineer built
BillBuddy: residents type a question into a web widget, BillBuddy reads
their account data and the question, and returns a plain-text answer.
It has been running in production for two months. Here is what the team
knows about how it actually operates today:

  1. The prompt template is a single string constant in `app.py`. The
     one engineer who maintains BillBuddy edits it directly and
     redeploys whenever a resident complaint suggests a wording tweak;
     there is no separate review step and no record of prior wording.

  2. Before any prompt change ships, the engineer reads the new output
     for 2-3 questions they type in themselves and judges "does this
     look right." There is no fixed set of representative resident
     questions used consistently across changes.

  3. BillBuddy calls a hosted model API for every question, including
     when the same resident re-submits the exact same question twice in
     a row (a common pattern when the widget's submit button is slow to
     respond and residents click it again). Nobody has measured what a
     single BillBuddy answer costs or how that scales with resident
     volume.

  4. When the model API returns an error (timeout, rate limit, content
     filter), BillBuddy's widget shows a raw, technical error message
     ("Error: request failed") to the resident, with no retry attempt
     and no friendlier fallback message.

  5. Prompt changes go live to all residents the moment the engineer
     redeploys -- there is no smaller-traffic exposure step, and no
     record of which prompt version was live at any past point in time.

  6. BillBuddy's only log output is a generic web-server access log
     (timestamp, IP, HTTP status). There is no record, per request, of
     which prompt version answered, what it cost, how long it took, or
     what the resident actually asked and was told.

YOUR TASK
---------
For each of the six numbered facts above, in DIAGNOSIS below: identify
the single stack layer it maps to, write the evidence in your own
words, and write ONE concrete engineering fix (not "be more careful").
Then set PRIORITIZED_ORDER to the order you'd tackle the six fixes in
(a list of the six layer IDs, most urgent first), and write
JUSTIFICATION explaining your prioritization in 2-4 sentences.

Fill in every TODO, then run:

    python3 starter.py

to see a structural self-check (this project is open-ended, so the
check verifies your diagnosis is complete and well-formed, not that it
matches one exact wording -- compare your reasoning against
solution.py for a full reference diagnosis).
"""

STACK_LAYERS = {
    "L1": "Prompt / Interface",
    "L2": "Evaluation",
    "L3": "Cost / Latency",
    "L4": "Reliability",
    "L5": "Deployment",
    "L6": "Observability",
}

# TODO: for each fact (1-6 above), fill in "layer" (one of the IDs above),
# "evidence" (a sentence in your own words), and "fix" (one concrete
# engineering change, at least 15 characters).
DIAGNOSIS = {
    "fact_1_prompt_editing": {
        "layer": "",     # TODO
        "evidence": "",  # TODO
        "fix": "",       # TODO
    },
    "fact_2_testing_process": {
        "layer": "",     # TODO
        "evidence": "",  # TODO
        "fix": "",       # TODO
    },
    "fact_3_cost_measurement": {
        "layer": "",     # TODO
        "evidence": "",  # TODO
        "fix": "",       # TODO
    },
    "fact_4_error_handling": {
        "layer": "",     # TODO
        "evidence": "",  # TODO
        "fix": "",       # TODO
    },
    "fact_5_rollout": {
        "layer": "",     # TODO
        "evidence": "",  # TODO
        "fix": "",       # TODO
    },
    "fact_6_logging": {
        "layer": "",     # TODO
        "evidence": "",  # TODO
        "fix": "",       # TODO
    },
}

# TODO: order the six layer IDs (e.g. ["L2", "L6", ...]) from most to
# least urgent to fix, in your judgment.
PRIORITIZED_ORDER = []

# TODO: 2-4 sentences justifying your prioritization above.
JUSTIFICATION = ""


# ===========================================================================
# Structural self-check -- do not need to edit anything below this line.
# This project is open-ended (there is more than one defensible fix per
# gap), so this check verifies completeness and internal consistency, not
# an exact match. Compare your full reasoning against solution.py.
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
    print("Chapter 1 Project -- Structural Self-Check")
    print("=" * 60)

    diag_errors = check_diagnosis()
    pri_errors = check_priority()
    all_errors = diag_errors + pri_errors

    if not all_errors:
        print("PASS -- diagnosis is complete, well-formed, and covers all 6 layers.")
        print("Now compare your reasoning (not just structure) against solution.py,")
        print("and check your work against RUBRIC.md before considering this project done.")
    else:
        print(f"{len(all_errors)} issue(s) found:")
        for e in all_errors:
            print(f"  - {e}")
        print("\nFix the issues above and re-run this file.")


if __name__ == "__main__":
    main()
