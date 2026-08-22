"""
Chapter 6 Project: Calibrate a Judge and Design Human-in-the-Loop Review
for SupportScribe -- REFERENCE SOLUTION

See starter.py for the full scenario and instructions. This is one
complete, valid, well-reasoned response -- not the only correct answer
for the open-ended reasoning fields (Parts 1 and 2). The calibration
arithmetic (Part 3), bias identification (Part 4), and sampling
arithmetic (Part 5) each have one objectively correct answer, the same
way Chapter 5's project golden-set inclusion set did.
"""

# ---------------------------------------------------------------------------
# Part 1 -- Judge rubric design for SupportScribe's free-text
# "resolution_explanation" field (the customer-facing paragraph a
# support agent's decision gets translated into).
# ---------------------------------------------------------------------------
explanation_quality_rubric = {
    5: "Names the specific decision and the concrete reason for it in plain language, states the refund amount (or why none applies) without hedging, and gives the customer a clear next step if one exists.",
    4: "Covers the decision and reason accurately but is slightly more formal or templated than necessary; a customer could still act on it without follow-up questions.",
    3: "Technically accurate but generic enough that a customer might need to ask a follow-up question to understand exactly why the decision was made.",
    2: "States the decision but the reasoning is vague, boilerplate, or only loosely connected to the customer's actual dispute.",
    1: "Reads as a bare status-code translation with no real explanation, or omits a required detail (refund amount, decision reason) entirely.",
}

# ---------------------------------------------------------------------------
# Part 2 -- Judge-model choice.
# ---------------------------------------------------------------------------
CANDIDATE_JUDGE_MODELS = {
    "model_a": "The exact same fine-tuned model used to generate SupportScribe's explanations.",
    "model_b": "A distinct, independently-trained model from a different provider than the generator.",
    "model_c": "A smaller, cheaper distilled version of the same generator model family.",
}

judge_model_choice = "model_b"
judge_model_reasoning = (
    "model_a and model_c both share the generator's model family, which is "
    "exactly the setup that invites self-preference bias -- a judge tends "
    "to favor text that feels familiar to it, independent of actual "
    "quality. model_b is a distinct model from a different provider, which "
    "removes the most direct version of that bias before calibration even "
    "starts."
)

# ---------------------------------------------------------------------------
# Part 3 -- Judge calibration against real human labels.
# ---------------------------------------------------------------------------
JUDGE_SCORES = [5, 4, 3, 5, 2, 4, 3, 5, 4, 2, 4, 5]
HUMAN_SCORES = [5, 4, 4, 5, 3, 4, 2, 5, 4, 5, 4, 2]

TRUST_BAR = 0.85


def judge_agreement_rate(judge_scores, human_scores, tolerance=1):
    paired = list(zip(judge_scores, human_scores))
    agree = sum(1 for j, h in paired if abs(j - h) <= tolerance)
    return agree / len(paired)


calibration_agreement_rate = judge_agreement_rate(JUDGE_SCORES, HUMAN_SCORES, tolerance=1)
judge_ready_for_production = calibration_agreement_rate >= TRUST_BAR
calibration_finding = (
    "At 10/12 cases agreeing within one rubric point (83.3%), the judge "
    "falls short of the 85% trust bar. It is not yet ready to score real "
    "traffic unsupervised -- until recalibrated (a larger reference set, a "
    "sharper rubric, or a different judge model), human review needs to "
    "cover a larger share of explanations than it would once the judge "
    "clears the bar, which directly raises Part 5's sampling rates below."
)

# ---------------------------------------------------------------------------
# Part 4 -- Bias identification from SupportScribe's own real incidents.
# ---------------------------------------------------------------------------
BIAS_INCIDENTS = {
    "incident_1": "The judge and the response generator are both instances of the same fine-tuned model; audits show the judge scores SupportScribe's own explanations an average of 0.6 points higher than equally-detailed human-written explanations.",
    "incident_2": "In pairwise trials comparing two candidate explanations, swapping which one appeared first in the prompt changed the judge's chosen winner in 22% of cases.",
    "incident_3": "Explanations padded with extra boilerplate policy language score higher from the judge than concise explanations covering the same facts.",
    "incident_4": "Quarterly agreement checks show the judge's agreement with human reviewers sliding from 89% to 81% to 74% over three consecutive quarters, with no changes made to the judge's prompt or model.",
}

bias_identification_answers = {
    "incident_1": "self_preference",
    "incident_2": "position",
    "incident_3": "verbosity",
    "incident_4": "drift",
}

# ---------------------------------------------------------------------------
# Part 5 -- Human-in-the-loop sampling and escalation design.
# ---------------------------------------------------------------------------
WEEKLY_VOLUME = 5000
PRIORITY_LOW_CONFIDENCE = 60
PRIORITY_HIGH_REFUND = 40
PRIORITY_REPEAT_DISPUTE = 20
BASELINE_SAMPLE_RATE = 0.025

_priority_count = PRIORITY_LOW_CONFIDENCE + PRIORITY_HIGH_REFUND + PRIORITY_REPEAT_DISPUTE
_remaining_volume = WEEKLY_VOLUME - _priority_count
_baseline_count = round(_remaining_volume * BASELINE_SAMPLE_RATE)
total_human_reviewed_per_week = _priority_count + _baseline_count

ESCALATION_ATTRIBUTES = {
    "judge_confidence_low": "The judge reported low confidence in its own explanation-quality score.",
    "refund_amount_over_500": "The refund decision involves more than $500.",
    "customer_disputed_previously": "The customer has disputed a SupportScribe decision at least once before.",
    "decision_code_is_approved": "The decision_code is 'approved' (the customer got the refund they wanted).",
    "explanation_passes_length_check": "The drafted explanation is within the deterministic length limit.",
}

escalation_trigger_answers = {
    "judge_confidence_low": True,
    "refund_amount_over_500": True,
    "customer_disputed_previously": True,
    "decision_code_is_approved": False,
    "explanation_passes_length_check": False,
}


# ===========================================================================
# Structural self-check -- identical to starter.py.
# ===========================================================================

CORRECT_BIAS_ANSWERS = {
    "incident_1": "self_preference",
    "incident_2": "position",
    "incident_3": "verbosity",
    "incident_4": "drift",
}

CORRECT_ESCALATION_ANSWERS = {
    "judge_confidence_low": True,
    "refund_amount_over_500": True,
    "customer_disputed_previously": True,
    "decision_code_is_approved": False,
    "explanation_passes_length_check": False,
}


def check():
    checks = []

    rubric_valid = (
        set(explanation_quality_rubric.keys()) == {1, 2, 3, 4, 5}
        and all(len(str(v).strip()) >= 15 for v in explanation_quality_rubric.values())
    )
    checks.append((
        "Rubric has all 5 levels, each with a real, concrete description (15+ chars)",
        rubric_valid,
    ))

    judge_choice_valid = (
        judge_model_choice in CANDIDATE_JUDGE_MODELS
        and judge_model_choice != "model_a"
        and len(judge_model_reasoning.strip()) >= 20
    )
    checks.append((
        "Judge model chosen is distinct from the generator model, with real reasoning (20+ chars)",
        judge_choice_valid,
    ))

    expected_rate = judge_agreement_rate(JUDGE_SCORES, HUMAN_SCORES, tolerance=1)
    rate_correct = abs(calibration_agreement_rate - expected_rate) < 1e-9
    checks.append((
        "Calibration agreement rate correctly computed from JUDGE_SCORES/HUMAN_SCORES",
        rate_correct,
    ))

    readiness_correct = judge_ready_for_production == (expected_rate >= TRUST_BAR)
    checks.append((
        "Production-readiness decision correctly compares the agreement rate to the trust bar",
        readiness_correct,
    ))
    checks.append((
        "Calibration finding is a real, descriptive note (20+ chars), not a placeholder",
        len(calibration_finding.strip()) >= 20,
    ))

    bias_all_classified = all(
        bias_identification_answers.get(k, "").strip().lower() in
        {"self_preference", "position", "verbosity", "drift"}
        for k in BIAS_INCIDENTS
    )
    checks.append((
        "All 4 bias incidents classified with a valid bias type",
        bias_all_classified,
    ))
    bias_correct = all(
        bias_identification_answers.get(k, "").strip().lower() == v
        for k, v in CORRECT_BIAS_ANSWERS.items()
    )
    checks.append((
        "All 4 bias incidents correctly identified (architecture check)",
        bias_correct,
    ))

    expected_priority = PRIORITY_LOW_CONFIDENCE + PRIORITY_HIGH_REFUND + PRIORITY_REPEAT_DISPUTE
    expected_baseline = round((WEEKLY_VOLUME - expected_priority) * BASELINE_SAMPLE_RATE)
    expected_total = expected_priority + expected_baseline
    checks.append((
        "Total weekly human-reviewed count correctly computed from priority + baseline sampling",
        total_human_reviewed_per_week == expected_total,
    ))

    escalation_all_filled = all(
        escalation_trigger_answers.get(k) in (True, False)
        for k in ESCALATION_ATTRIBUTES
    )
    checks.append((
        "All 5 escalation-trigger attributes classified (True/False)",
        escalation_all_filled,
    ))
    escalation_correct = all(
        escalation_trigger_answers.get(k) is v
        for k, v in CORRECT_ESCALATION_ANSWERS.items()
    )
    checks.append((
        "All 5 escalation-trigger attributes correctly classified (architecture check)",
        escalation_correct,
    ))

    return checks


def main():
    print("SupportScribe Judge Calibration + Human-in-the-Loop Design -- Structural Self-Check (REFERENCE SOLUTION)")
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
