"""
Chapter 2 Project (L1 Guided, part 2 of 2): Design SmileLine's Architecture

This project completes the course's L1 Guided project, per the
curriculum map's project ladder ("Diagnose a given LLM feature's stack
gaps and design a fix plan," ships after Chapter 2). Chapter 1's project
had you DIAGNOSE an existing system (BillBuddy) using the six-layer
stack. This project has you DESIGN a new one from a business
requirement, using Chapter 2's full method -- the "design a fix plan"
half of the same arc.

THE BUSINESS REQUIREMENT

Amberlea Dental Group runs 12 dental offices. Leadership wants a
texting assistant, "SmileLine," patients can message about anything
related to their care, in one running conversation:

  - "Is this urgent enough that I need to be seen today?" (a described
    symptom)
  - "About how much would a filling/cleaning/root canal cost me?"
  - "Can I move my Thursday appointment?"

Patients often text while in pain, on a break at work, or between
errands -- they expect a fast reply, not a hold queue. Leadership wants
this live across all 12 offices within the quarter.

YOUR TASK

Nobody has designed SmileLine's architecture yet. Using Chapter 2's
method, fill in every TODO below:

  1. Request path decision + justification.
  2. Deterministic vs. nondeterministic classification for six named
     subtasks, each with a short reason.
  3. Architecture decision (prompt / RAG / fine-tune / agent) + a
     justification that explicitly says why the other three don't fit.
  4. At least four failure modes, each with a specific first control.
  5. A real, specific design answer for all six of Chapter 1's stack
     layers, applied to SmileLine.

This is intentionally open-ended -- there's more than one defensible
design for several of these. The script below runs a STRUCTURAL
self-check (are all fields present, non-trivial, and internally
consistent), not a check of whether your specific wording matches a
reference answer.

How to run it:

    python3 starter.py

Then compare your reasoning against solution.py and self-grade with
RUBRIC.md.
"""

REQUIREMENT = (
    "Amberlea Dental Group patients should be able to text SmileLine "
    "about a symptom's urgency, a procedure's approximate cost, or a "
    "reschedule request, in one running conversation, with fast replies, "
    "across all 12 offices within the quarter."
)

VALID_REQUEST_PATHS = {"sync", "async", "streaming"}
VALID_ARCHITECTURES = {"prompt", "rag", "fine-tune", "agent"}

# ---------------------------------------------------------------------------
# Part 1 -- Request path
# ---------------------------------------------------------------------------
REQUEST_PATH_DECISION = ""        # TODO: one of VALID_REQUEST_PATHS
REQUEST_PATH_JUSTIFICATION = ""   # TODO: 2+ sentences, your own words

# ---------------------------------------------------------------------------
# Part 2 -- Deterministic vs. nondeterministic, six SmileLine subtasks
# ---------------------------------------------------------------------------
SUBTASKS = {
    "symptom_urgency_judgment": (
        "Reading a patient's free-text description of a symptom (e.g. "
        "'my crown came off and it hurts a lot') and judging whether it "
        "sounds urgent enough to recommend same-day care."
    ),
    "procedure_cost_lookup": (
        "Reporting the approximate cost of a named, standard procedure "
        "(e.g. 'a filling') from the practice's published price list."
    ),
    "appointment_availability_check": (
        "Checking which specific time slots are actually open at a "
        "given office for rescheduling."
    ),
    "executing_the_reschedule": (
        "Actually writing the change to the practice's scheduling "
        "system once a new time is agreed."
    ),
    "composing_the_reply": (
        "Writing the actual text message back to the patient in clear, "
        "calm, appropriately reassuring language."
    ),
    "escalation_flag_decision": (
        "Deciding whether a given conversation needs to be flagged for "
        "a human staff member to call the patient directly, based on "
        "the urgency judgment above."
    ),
}

# TODO: for each subtask, classify True (deterministic -- push to code)
# or False (nondeterministic -- the model's job), and give a short
# (15+ character) reason in your own words.
subtask_classifications = {
    "symptom_urgency_judgment": {"deterministic": None, "reason": ""},
    "procedure_cost_lookup": {"deterministic": None, "reason": ""},
    "appointment_availability_check": {"deterministic": None, "reason": ""},
    "executing_the_reschedule": {"deterministic": None, "reason": ""},
    "composing_the_reply": {"deterministic": None, "reason": ""},
    "escalation_flag_decision": {"deterministic": None, "reason": ""},
}

# ---------------------------------------------------------------------------
# Part 3 -- Architecture decision
# ---------------------------------------------------------------------------
ARCHITECTURE_DECISION = ""        # TODO: one of VALID_ARCHITECTURES
ARCHITECTURE_JUSTIFICATION = ""   # TODO: must explain why the OTHER
                                   # three options were not chosen, not
                                   # just why the chosen one works.

# ---------------------------------------------------------------------------
# Part 4 -- Failure modes (at least 4)
# ---------------------------------------------------------------------------
# TODO: add at least 4 entries. Each key is a short failure-mode name,
# each value is a dict with "what_fails" and "first_control", both
# real sentences (15+ characters), not placeholders.
FAILURE_MODES = {
    # "example_key": {"what_fails": "...", "first_control": "..."},
}

# ---------------------------------------------------------------------------
# Part 5 -- Six-layer stack mapping
# ---------------------------------------------------------------------------
STACK_LAYERS = {
    "L1": "Prompt / Interface",
    "L2": "Evaluation",
    "L3": "Cost / Latency",
    "L4": "Reliability",
    "L5": "Deployment",
    "L6": "Observability",
}

# TODO: for each layer, write a real, specific design answer for
# SmileLine (20+ characters each, not a restatement of the layer name).
STACK_ANSWERS = {
    "L1": "",
    "L2": "",
    "L3": "",
    "L4": "",
    "L5": "",
    "L6": "",
}


# ===========================================================================
# Structural self-check -- do not need to edit anything below this line.
# ===========================================================================

def check():
    checks = []

    checks.append((
        "Request path is a valid choice",
        REQUEST_PATH_DECISION.strip().lower() in VALID_REQUEST_PATHS,
    ))
    checks.append((
        "Request path justification is substantive (40+ chars)",
        len(REQUEST_PATH_JUSTIFICATION.strip()) >= 40,
    ))

    all_subtasks_classified = all(
        v.get("deterministic") in (True, False) and len(v.get("reason", "").strip()) >= 15
        for v in subtask_classifications.values()
    )
    checks.append((
        "All 6 subtasks classified with a real reason",
        all_subtasks_classified and len(subtask_classifications) == 6,
    ))

    checks.append((
        "Architecture decision is a valid choice",
        ARCHITECTURE_DECISION.strip().lower() in VALID_ARCHITECTURES,
    ))
    checks.append((
        "Architecture justification is substantive (60+ chars)",
        len(ARCHITECTURE_JUSTIFICATION.strip()) >= 60,
    ))

    valid_failure_modes = [
        v for v in FAILURE_MODES.values()
        if len(v.get("what_fails", "").strip()) >= 15
        and len(v.get("first_control", "").strip()) >= 15
    ]
    checks.append((
        "At least 4 real failure modes, each with a real control",
        len(valid_failure_modes) >= 4,
    ))

    all_layers_answered = all(
        len(STACK_ANSWERS.get(layer, "").strip()) >= 20
        for layer in STACK_LAYERS
    )
    checks.append((
        "All 6 stack layers have a real, specific design answer",
        all_layers_answered,
    ))

    return checks


def main():
    print("SmileLine Architecture Design -- Structural Self-Check")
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
            "Structure is complete. This does NOT mean your design is "
            "correct -- compare your reasoning against solution.py and "
            "self-grade with RUBRIC.md."
        )
    else:
        print("Fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
