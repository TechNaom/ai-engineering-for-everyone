"""
Chapter 7 Project: Design a Regression Gate for DispatchBrief
-- REFERENCE SOLUTION

See README.md for the full scenario. This file is a complete, valid
reference response -- run it directly to see a perfect structural
self-check, then compare its reasoning against your own and self-grade
with RUBRIC.md.
"""

# ---------------------------------------------------------------------------
# Part 1 -- Per-field threshold design.
# ---------------------------------------------------------------------------
DISPATCHBRIEF_FIELDS = {
    "load_status_match": "Exact enum match (on_time/delayed/at_risk) against the golden label.",
    "eta_variance_match": "Exact numeric match of the predicted ETA-variance minutes against the golden label.",
    "handoff_note_quality_judge": "Calibrated judge score of the free-text handoff note against an anchored rubric.",
}

threshold_design = {
    "load_status_match": {
        "threshold_type": "zero_tolerance",
        "reasoning": "An enum match either holds or it doesn't -- there is no acceptable degree of drift, so any drop from baseline is a real defect and should block outright.",
    },
    "eta_variance_match": {
        "threshold_type": "zero_tolerance",
        "reasoning": "This is an exact numeric match against a golden label, deterministic like load_status -- no ambiguity to tolerate, so zero tolerance is correct here too.",
    },
    "handoff_note_quality_judge": {
        "threshold_type": "tolerance_band",
        "reasoning": "A judge score has real, expected case-to-case noise even when nothing is actually wrong, so it needs a tolerance band sized to its own measured variance, not zero tolerance.",
    },
}

# ---------------------------------------------------------------------------
# Part 2 -- Regression computation.
# ---------------------------------------------------------------------------
BASELINE_SCORES = {"load_status_match": 1.0, "eta_variance_match": 1.0, "handoff_note_quality_judge": 0.84}
CANDIDATE_SCORES = {"load_status_match": 1.0, "eta_variance_match": 1.0, "handoff_note_quality_judge": 0.69}
THRESHOLDS = {"load_status_match": 0.0, "eta_variance_match": 0.0, "handoff_note_quality_judge": 0.08}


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


_ex_report = compute_regression(CANDIDATE_SCORES, BASELINE_SCORES, THRESHOLDS)
handoff_note_regressed = _ex_report["handoff_note_quality_judge"]["regressed"]

regression_finding = (
    "Both deterministic fields (load_status_match, eta_variance_match) held exactly at "
    "baseline with zero delta. The judge-scored handoff_note_quality_judge field dropped "
    "from a baseline of 0.84 to 0.69 -- a 0.15 delta, which exceeds its 0.08 tolerance "
    "band, so it is a real regression, not just noise."
)

# ---------------------------------------------------------------------------
# Part 3 -- Gate decision.
# ---------------------------------------------------------------------------
FIELD_TYPES = {
    "load_status_match": "deterministic",
    "eta_variance_match": "deterministic",
    "handoff_note_quality_judge": "judge",
}
JUDGE_CONFIDENCE = {"handoff_note_quality_judge": "low"}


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


gate_result, _ex_reasons = gate_decision(_ex_report, FIELD_TYPES, JUDGE_CONFIDENCE)

# ---------------------------------------------------------------------------
# Part 4 -- Baseline-update decision.
# ---------------------------------------------------------------------------
HUMAN_VERDICT = "rejected"  # the supervisor rejected the change after review

# The gate returned NEEDS_HUMAN_REVIEW, and the human reviewer rejected the
# change -- the candidate was never actually accepted, so the baseline must
# stay at BASELINE_SCORES, not move to CANDIDATE_SCORES.
should_update_baseline = False

# ---------------------------------------------------------------------------
# Part 5 -- Incident classification.
# ---------------------------------------------------------------------------
INCIDENTS = {
    "incident_1": "load_status exact-matched baseline in every case, and the judge field scored within its tolerance band -- the gate returned PASS and no human reviewed it.",
    "incident_2": "eta_variance_match dropped from a perfect baseline after a schema change, and the gate blocked the merge immediately with no judge involved.",
    "incident_3": "The handoff-note judge score dropped 19 points from baseline; the judge reported low confidence because that week's case mix was unusually varied, and the change was routed to a dispatch supervisor for a human call before merging.",
    "incident_4": "A year-old fixed floor of 55/100 was the only check in place. The handoff-note judge score fell from a baseline of 91 to 58 -- comfortably above the floor -- and the change merged automatically with no comparison to the prior baseline at all.",
}

incident_classifications = {
    "incident_1": "correctly_passed",
    "incident_2": "correctly_blocked",
    "incident_3": "correctly_escalated",
    "incident_4": "floor_only_miss",
}


# ===========================================================================
# Structural self-check -- identical to starter.py.
# ===========================================================================

VALID_THRESHOLD_TYPES = {"zero_tolerance", "tolerance_band"}
CORRECT_THRESHOLD_TYPES = {
    "load_status_match": "zero_tolerance",
    "eta_variance_match": "zero_tolerance",
    "handoff_note_quality_judge": "tolerance_band",
}

CORRECT_INCIDENT_ANSWERS = {
    "incident_1": "correctly_passed",
    "incident_2": "correctly_blocked",
    "incident_3": "correctly_escalated",
    "incident_4": "floor_only_miss",
}


def check():
    checks = []

    threshold_design_complete = all(
        threshold_design.get(f, {}).get("threshold_type") in VALID_THRESHOLD_TYPES
        and len(str(threshold_design.get(f, {}).get("reasoning", "")).strip()) >= 20
        for f in DISPATCHBRIEF_FIELDS
    )
    checks.append((
        "All 3 fields have a valid threshold_type and real reasoning (20+ chars)",
        threshold_design_complete,
    ))
    threshold_design_correct = all(
        threshold_design.get(f, {}).get("threshold_type") == v
        for f, v in CORRECT_THRESHOLD_TYPES.items()
    )
    checks.append((
        "All 3 threshold types correctly assigned (architecture check)",
        threshold_design_correct,
    ))

    expected_report = compute_regression(CANDIDATE_SCORES, BASELINE_SCORES, THRESHOLDS)
    expected_regressed = expected_report["handoff_note_quality_judge"]["regressed"]
    checks.append((
        "handoff_note_quality_judge regression correctly computed",
        handoff_note_regressed is expected_regressed,
    ))
    checks.append((
        "Regression finding is a real, descriptive note (20+ chars), not a placeholder",
        len(regression_finding.strip()) >= 20,
    ))

    expected_decision, _ = gate_decision(expected_report, FIELD_TYPES, JUDGE_CONFIDENCE)
    checks.append((
        "Gate decision correctly computed from the regression report",
        gate_result == expected_decision,
    ))

    expected_update = (expected_decision == "PASS") or (
        expected_decision == "NEEDS_HUMAN_REVIEW" and HUMAN_VERDICT == "approved"
    )
    checks.append((
        "Baseline-update decision correctly follows the gate result and human verdict",
        should_update_baseline is expected_update,
    ))

    incidents_all_classified = all(
        incident_classifications.get(k, "").strip().lower() in
        {"correctly_passed", "correctly_blocked", "correctly_escalated", "floor_only_miss"}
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
    print("DispatchBrief Regression-Gate Design -- Structural Self-Check (REFERENCE SOLUTION)")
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
        print("Structure is complete. Compare against RUBRIC.md's closing section for the full grading argument.")
    else:
        print("Fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
