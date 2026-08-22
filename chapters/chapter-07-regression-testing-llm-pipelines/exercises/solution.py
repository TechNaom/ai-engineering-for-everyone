"""
Chapter 7 Exercises: Regression Testing LLM Pipelines
-- REFERENCE SOLUTION

See starter.py for the full scenario description and instructions. This
file is the completed reference answer key -- run it directly to see a
perfect score.
"""

DISPUTEDRAFT_DECISION_CODES = ["approved", "denied", "partial"]

# ---------------------------------------------------------------------------
# Exercise 1 -- Threshold-type classification.
# ---------------------------------------------------------------------------
EXERCISE_1_CHECKS = {
    "check_decision_code_match": "The predicted decision_code must exactly equal the golden label's approved/denied/partial value.",
    "check_dispute_amount_match": "The predicted dispute_amount must exactly equal the golden label's dollar figure.",
    "check_explanation_quality_judge": "A calibrated judge scores the free-text explanation paragraph against an anchored 1-5 rubric.",
    "check_explanation_length_limit": "The drafted explanation must be no longer than 500 characters.",
}

exercise_1_answers = {
    "check_decision_code_match": "zero_tolerance",
    "check_dispute_amount_match": "zero_tolerance",
    "check_explanation_quality_judge": "tolerance_band",
    "check_explanation_length_limit": "zero_tolerance",
}

# ---------------------------------------------------------------------------
# Exercise 2 -- Gate-outcome classification.
# ---------------------------------------------------------------------------
EXERCISE_2_SCENARIOS = {
    "scenario_a": "decision_code_match regresses from baseline (a deterministic field).",
    "scenario_b": "explanation_quality_judge regresses from baseline, and the judge reports high confidence in its score.",
    "scenario_c": "explanation_quality_judge regresses from baseline, and the judge reports low confidence in its score.",
    "scenario_d": "No field regresses from baseline at all.",
}

exercise_2_answers = {
    "scenario_a": "BLOCK",
    "scenario_b": "BLOCK",
    "scenario_c": "NEEDS_HUMAN_REVIEW",
    "scenario_d": "PASS",
}

# ---------------------------------------------------------------------------
# Exercise 3 -- Threshold-design audit.
# ---------------------------------------------------------------------------
EXERCISE_3_DESIGNS = {
    "design_a": "One 85% aggregate score threshold applied to every field, deterministic and judge-scored alike.",
    "design_b": "Zero tolerance for decision_code and dispute_amount; a 12-point tolerance band for the judge-scored explanation field, sized from its own historical variance.",
    "design_c": "A single global regression delta of 5% applied uniformly across all three fields regardless of type.",
    "design_d": "Per-field thresholds set individually: zero tolerance on both deterministic fields, a wider band on the judge field.",
}

exercise_3_answers = {
    "design_a": "bad",
    "design_b": "good",
    "design_c": "bad",
    "design_d": "good",
}

# ---------------------------------------------------------------------------
# Exercise 4 (production-gear) -- Regression computation arithmetic.
# ---------------------------------------------------------------------------
BASELINE_SCORES = {"decision_code_match": 1.0, "dispute_amount_match": 1.0, "explanation_quality_judge": 0.86}
CURRENT_SCORES = {"decision_code_match": 1.0, "dispute_amount_match": 1.0, "explanation_quality_judge": 0.69}
THRESHOLDS = {"decision_code_match": 0.0, "dispute_amount_match": 0.0, "explanation_quality_judge": 0.10}


def compute_regression(current_scores, baseline_scores, thresholds):
    report = {}
    for field, baseline in baseline_scores.items():
        current = current_scores.get(field)
        delta = current - baseline
        allowed = thresholds.get(field, 0.0)
        report[field] = {
            "baseline": baseline, "current": current,
            "delta": round(delta, 4), "regressed": delta < -allowed,
        }
    return report


_ex4_report = compute_regression(CURRENT_SCORES, BASELINE_SCORES, THRESHOLDS)
exercise_4_explanation_regressed = _ex4_report["explanation_quality_judge"]["regressed"]

# ---------------------------------------------------------------------------
# Exercise 5 (production-gear) -- Gate decision arithmetic.
# ---------------------------------------------------------------------------
FIELD_TYPES = {
    "decision_code_match": "deterministic",
    "dispute_amount_match": "deterministic",
    "explanation_quality_judge": "judge",
}
JUDGE_CONFIDENCE = {"explanation_quality_judge": "high"}


def gate_decision(regression_report, field_types, judge_confidence):
    blockers, escalations = [], []
    for field, result in regression_report.items():
        if not result["regressed"]:
            continue
        if field_types[field] == "deterministic":
            blockers.append(field)
        elif judge_confidence.get(field, "low") == "high":
            blockers.append(field)
        else:
            escalations.append(field)
    if blockers:
        return "BLOCK", blockers
    if escalations:
        return "NEEDS_HUMAN_REVIEW", escalations
    return "PASS", []


exercise_5_decision, _ex5_reasons = gate_decision(_ex4_report, FIELD_TYPES, JUDGE_CONFIDENCE)

# ---------------------------------------------------------------------------
# Exercise 6 (production-gear) -- Baseline update decision.
# ---------------------------------------------------------------------------
EXERCISE_6_OUTCOMES = {
    "outcome_pass": "The gate returned PASS.",
    "outcome_block": "The gate returned BLOCK.",
    "outcome_escalated_then_approved": "The gate returned NEEDS_HUMAN_REVIEW, and a human explicitly approved the change after reviewing it.",
    "outcome_escalated_then_rejected": "The gate returned NEEDS_HUMAN_REVIEW, and a human explicitly rejected the change after reviewing it.",
}

exercise_6_answers = {
    "outcome_pass": True,
    "outcome_block": False,
    "outcome_escalated_then_approved": True,
    "outcome_escalated_then_rejected": False,
}

# ---------------------------------------------------------------------------
# Exercise 7 (production-gear) -- Field-threshold-type assignment.
# ---------------------------------------------------------------------------
EXERCISE_7_FIELDS = {
    "decision_code_match": "Exact enum match against the golden label.",
    "dispute_amount_match": "Exact dollar-figure match against the golden label.",
    "explanation_quality_judge": "Calibrated judge score against an anchored rubric.",
    "explanation_length_limit": "Deterministic character-count ceiling.",
    "required_disclaimer_present": "Deterministic required-substring check for a liability disclaimer.",
}

exercise_7_answers = {
    "decision_code_match": "zero_tolerance",
    "dispute_amount_match": "zero_tolerance",
    "explanation_quality_judge": "tolerance_band",
    "explanation_length_limit": "zero_tolerance",
    "required_disclaimer_present": "zero_tolerance",
}

# ---------------------------------------------------------------------------
# Exercise 8 (production-gear) -- Method ordering.
#   a. Update the baseline only after the candidate is accepted.
#   b. Compute per-field deltas against the immutable baseline.
#   c. Set a per-field threshold before running any comparison.
#   d. Route low-confidence judge regressions to human review instead
#      of auto-deciding.
# ---------------------------------------------------------------------------
exercise_8_order = ["c", "b", "d", "a"]


# ===========================================================================
# Scoring harness -- identical to starter.py.
# ===========================================================================

def score_exercise_1():
    key = {
        "check_decision_code_match": "zero_tolerance",
        "check_dispute_amount_match": "zero_tolerance",
        "check_explanation_quality_judge": "tolerance_band",
        "check_explanation_length_limit": "zero_tolerance",
    }
    correct = sum(
        1 for k, v in key.items()
        if exercise_1_answers.get(k, "").strip().lower() == v
    )
    return correct, len(key)


def score_exercise_2():
    key = {
        "scenario_a": "BLOCK",
        "scenario_b": "BLOCK",
        "scenario_c": "NEEDS_HUMAN_REVIEW",
        "scenario_d": "PASS",
    }
    correct = sum(
        1 for k, v in key.items()
        if exercise_2_answers.get(k, "").strip().upper() == v
    )
    return correct, len(key)


def score_exercise_3():
    key = {
        "design_a": "bad",
        "design_b": "good",
        "design_c": "bad",
        "design_d": "good",
    }
    correct = sum(
        1 for k, v in key.items()
        if exercise_3_answers.get(k, "").strip().lower() == v
    )
    return correct, len(key)


def score_exercise_4():
    report = compute_regression(CURRENT_SCORES, BASELINE_SCORES, THRESHOLDS)
    expected = report["explanation_quality_judge"]["regressed"]
    correct = 1 if exercise_4_explanation_regressed is expected else 0
    return correct, 1


def score_exercise_5():
    report = compute_regression(CURRENT_SCORES, BASELINE_SCORES, THRESHOLDS)
    expected_decision, _ = gate_decision(report, FIELD_TYPES, JUDGE_CONFIDENCE)
    correct = 1 if exercise_5_decision == expected_decision else 0
    return correct, 1


def score_exercise_6():
    key = {
        "outcome_pass": True,
        "outcome_block": False,
        "outcome_escalated_then_approved": True,
        "outcome_escalated_then_rejected": False,
    }
    correct = sum(1 for k, v in key.items() if exercise_6_answers.get(k) is v)
    return correct, len(key)


def score_exercise_7():
    key = {
        "decision_code_match": "zero_tolerance",
        "dispute_amount_match": "zero_tolerance",
        "explanation_quality_judge": "tolerance_band",
        "explanation_length_limit": "zero_tolerance",
        "required_disclaimer_present": "zero_tolerance",
    }
    correct = sum(
        1 for k, v in key.items()
        if exercise_7_answers.get(k, "").strip().lower() == v
    )
    return correct, len(key)


def score_exercise_8():
    key = ["c", "b", "d", "a"]
    correct = 1 if [x.strip().lower() for x in exercise_8_order] == key else 0
    return correct, 1


def main():
    exercises = [
        ("Exercise 1 -- threshold-type classification", score_exercise_1),
        ("Exercise 2 -- gate-outcome classification", score_exercise_2),
        ("Exercise 3 -- threshold-design audit", score_exercise_3),
        ("Exercise 4 -- regression computation arithmetic", score_exercise_4),
        ("Exercise 5 -- gate decision arithmetic", score_exercise_5),
        ("Exercise 6 -- baseline update decision", score_exercise_6),
        ("Exercise 7 -- field-threshold-type assignment", score_exercise_7),
        ("Exercise 8 -- method ordering", score_exercise_8),
    ]

    total_correct = 0
    total_possible = 0
    print("Chapter 7 Exercises -- Score Report (REFERENCE SOLUTION)")
    print("=" * 60)
    for label, fn in exercises:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    if total_possible and total_correct == total_possible:
        print("Perfect score -- DisputeDraft's regression-gate design is fully reasoned through.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
