"""
Chapter 2 Project (L1 Guided, part 2 of 2): Design SmileLine's Architecture
-- REFERENCE SOLUTION

See starter.py for the full requirement and instructions. This is one
complete, valid, well-reasoned design -- not the only correct answer.
Compare your own design's reasoning quality against this one, not its
exact wording.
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
REQUEST_PATH_DECISION = "streaming"
REQUEST_PATH_JUSTIFICATION = (
    "A patient is actively waiting on their phone for a reply, often in "
    "discomfort, so this is not an async, fire-and-forget job. Replies "
    "involve a few sentences of explanation (urgency reasoning, a cost "
    "breakdown), which takes long enough that a blocking synchronous "
    "call would feel slow; streaming the reply over SMS-adjacent chat UI "
    "(rendered progressively in the patient's messaging app view, or via "
    "an in-app chat widget) gets a first partial acknowledgment to the "
    "patient fast, then fills in the rest, the same time-to-first-token "
    "logic this chapter applied to PortfolioPilot."
)

# ---------------------------------------------------------------------------
# Part 2 -- Deterministic vs. nondeterministic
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

subtask_classifications = {
    "symptom_urgency_judgment": {
        "deterministic": False,
        "reason": (
            "Free-text symptom description has no single correct "
            "urgency score computable from a lookup table -- it needs "
            "language understanding and judgment, so it's the model's "
            "job, feeding a deterministic escalation rule downstream."
        ),
    },
    "procedure_cost_lookup": {
        "deterministic": True,
        "reason": (
            "One correct number exists per procedure on a published "
            "price list -- a tool call to that list, never the model "
            "recalling or estimating a price from memory."
        ),
    },
    "appointment_availability_check": {
        "deterministic": True,
        "reason": (
            "The scheduling system is the one source of truth for open "
            "slots -- a live tool call, not something the model should "
            "guess or remember from earlier in the conversation."
        ),
    },
    "executing_the_reschedule": {
        "deterministic": True,
        "reason": (
            "Writing the actual calendar change is a deterministic "
            "system action once a slot is confirmed -- code executes "
            "it; the model only decides when to trigger it and confirms "
            "with the patient first."
        ),
    },
    "composing_the_reply": {
        "deterministic": False,
        "reason": (
            "Clear, calm, appropriately reassuring phrasing is genuine "
            "language synthesis with no single correct wording -- this "
            "is the model's actual job in the feature."
        ),
    },
    "escalation_flag_decision": {
        "deterministic": True,
        "reason": (
            "Once the model has produced an urgency judgment, whether "
            "that judgment crosses the escalation threshold is a fixed "
            "rule (e.g. 'urgent' or 'severe pain' triggers escalation), "
            "not something re-decided by the model each time -- keeping "
            "the actual trigger deterministic makes it auditable."
        ),
    },
}

# ---------------------------------------------------------------------------
# Part 3 -- Architecture decision
# ---------------------------------------------------------------------------
ARCHITECTURE_DECISION = "prompt"
ARCHITECTURE_JUSTIFICATION = (
    "A plain prompt with tool calling (price-list lookup, scheduling API, "
    "escalation-flag rule) is sufficient: the task is bounded -- three "
    "known question types -- and doesn't require an unknown-length, "
    "model-directed sequence of steps, so a full agent is unjustified "
    "extra risk for a healthcare-adjacent, real-appointment-changing "
    "feature; a fixed workflow with a human-confirmed reschedule step is "
    "safer and simpler. RAG doesn't fit because none of the three "
    "question types depend on a large, frequently changing document "
    "corpus needing citation -- prices and slots come from small, "
    "structured, live systems, not a text corpus. Fine-tuning doesn't "
    "fit because nothing here needs a stable, hard-to-prompt format or "
    "a smaller/cheaper model at very high volume -- SmileLine's volume "
    "(12 offices) doesn't come close to the scale where fine-tuning's "
    "cost pays for itself, and plain prompting plus a golden set (this "
    "course's Chapters 3-7) can hold the tone requirement."
)

# ---------------------------------------------------------------------------
# Part 4 -- Failure modes
# ---------------------------------------------------------------------------
FAILURE_MODES = {
    "scheduling_api_down": {
        "what_fails": (
            "The scheduling system's API times out or errors while "
            "checking open slots for a reschedule request."
        ),
        "first_control": (
            "Bounded retry (e.g. 2 attempts with backoff), then a "
            "spoken fallback telling the patient a staff member will "
            "confirm the new time by phone, rather than the model "
            "guessing an available slot."
        ),
    },
    "urgent_symptom_misjudged_as_routine": {
        "what_fails": (
            "The model underestimates a genuinely urgent symptom's "
            "severity and doesn't flag it for escalation."
        ),
        "first_control": (
            "A conservative escalation threshold (bias toward "
            "over-escalating rather than under-escalating) plus a "
            "golden set of real urgent-symptom examples run against "
            "every prompt change before it ships, per this course's "
            "evaluation-driven-development discipline."
        ),
    },
    "model_provider_outage": {
        "what_fails": (
            "The primary model provider has an outage during business "
            "hours, when patients are actively texting in."
        ),
        "first_control": (
            "A secondary model provider behind a circuit breaker, "
            "load-tested in advance rather than assumed to work -- this "
            "chapter's own cited point that an untested fallback is not "
            "a real fallback."
        ),
    },
    "reschedule_executed_without_confirmation": {
        "what_fails": (
            "A reschedule gets written to the calendar system based on "
            "a misread of the patient's intent, without the patient "
            "actually confirming the new time first."
        ),
        "first_control": (
            "Require an explicit patient confirmation step (a "
            "yes/no reply to a stated new time) before "
            "executing_the_reschedule's tool call ever fires -- the "
            "deterministic action never runs on inferred intent alone."
        ),
    },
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

STACK_ANSWERS = {
    "L1": (
        "A versioned system prompt plus three strict-mode tool schemas "
        "(price lookup, availability check, reschedule-write), reviewed "
        "before any change ships, with the reschedule tool never called "
        "without a prior patient confirmation turn."
    ),
    "L2": (
        "A golden set covering real question types across all three "
        "categories, weighted toward urgent-symptom examples, graded on "
        "whether the escalation flag fired correctly and whether any "
        "reported price/slot matches the tool's actual return value."
    ),
    "L3": (
        "A per-conversation cost ceiling and a time-to-first-token "
        "target for streaming, measured under a simulated multi-office "
        "load test, not just single-patient manual testing."
    ),
    "L4": (
        "Bounded retries with a spoken fallback on every tool call, a "
        "secondary model provider behind a load-tested circuit breaker, "
        "and a hard rule that no scheduling change executes without "
        "explicit patient confirmation."
    ),
    "L5": (
        "A canary at one office for at least a week before expanding to "
        "all 12, comparing escalation-flag rate and patient-reported "
        "satisfaction against the prior (non-AI) phone process."
    ),
    "L6": (
        "Real-time monitors on escalation-flag rate, tool-call failure "
        "rate, and a monitor specifically checking that every price or "
        "slot mentioned in a reply matches its corresponding tool "
        "call's return value, catching a repeat of PortfolioPilot's "
        "wrong-number failure mode before a patient is affected."
    ),
}


# ===========================================================================
# Structural self-check -- identical to starter.py.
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
    print("SmileLine Architecture Design -- Structural Self-Check (REFERENCE SOLUTION)")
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
