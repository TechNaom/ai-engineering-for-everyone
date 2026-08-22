"""
Chapter 7 Project: Design a Regression Gate for DispatchBrief

See README.md for the full scenario. Fill in every TODO below, then run:

    python3 starter.py

to see a structural self-check. This checks completeness and the facts
about DispatchBrief's fixture data and incident history that have one
objectively correct answer (the same way Chapter 6's project checked
its calibration arithmetic and bias-incident classifications) -- it
does not grade the open-ended reasoning prose in Part 1. Compare your
full response against solution.py, then self-grade against RUBRIC.md.
"""

# ---------------------------------------------------------------------------
# Part 1 -- Per-field threshold design. Marlstone Logistics Network's
# "DispatchBrief" tool produces three fields: load_status (deterministic
# enum), eta_variance (deterministic numeric), and a free-text handoff
# note (judge-scored, calibrated per Chapter 6). For each field, choose
# a threshold_type ("zero_tolerance" or "tolerance_band") and give a
# real reason (20+ characters) naming what makes that field the kind of
# field it is.
# ---------------------------------------------------------------------------
DISPATCHBRIEF_FIELDS = {
    "load_status_match": "Exact enum match (on_time/delayed/at_risk) against the golden label.",
    "eta_variance_match": "Exact numeric match of the predicted ETA-variance minutes against the golden label.",
    "handoff_note_quality_judge": "Calibrated judge score of the free-text handoff note against an anchored rubric.",
}

# TODO 1: fill in threshold_type and reasoning for each field.
threshold_design = {
    "load_status_match": {"threshold_type": "", "reasoning": ""},        # TODO
    "eta_variance_match": {"threshold_type": "", "reasoning": ""},       # TODO
    "handoff_note_quality_judge": {"threshold_type": "", "reasoning": ""},  # TODO
}

# ---------------------------------------------------------------------------
# Part 2 -- Regression computation. BASELINE_SCORES is the last accepted
# run's per-field scores; CANDIDATE_SCORES is this week's proposed
# prompt change. THRESHOLDS gives the allowed drop per field (0.0 means
# zero tolerance). Use compute_regression() (already implemented) to
# compute the regression report, then answer whether the judge-scored
# handoff-note field is regressed.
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


# TODO 2a: call compute_regression() and assign whether
# "handoff_note_quality_judge" is regressed here.
handoff_note_regressed = None  # TODO: bool

# TODO 2b: a real, descriptive finding (20+ characters) explaining what
# the regression report shows and why (which field regressed, by how
# much, against which threshold).
regression_finding = ""  # TODO

# ---------------------------------------------------------------------------
# Part 3 -- Gate decision. This week's handoff-note judge run reported
# LOW confidence (an unusually varied case mix that week). Use
# gate_decision() (already implemented) with FIELD_TYPES and
# JUDGE_CONFIDENCE below, applied to the regression report from Part 2,
# and assign the resulting decision string.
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


# TODO 3: assign the gate's decision string here (just the string).
gate_result = None  # TODO: str

# ---------------------------------------------------------------------------
# Part 4 -- Baseline-update decision. Following the NEEDS_HUMAN_REVIEW
# result from Part 3, a dispatch supervisor reviewed the change and
# HUMAN_VERDICT below records their decision. Should the stored baseline
# update to CANDIDATE_SCORES (True) or stay at BASELINE_SCORES (False)?
# ---------------------------------------------------------------------------
HUMAN_VERDICT = "rejected"  # the supervisor rejected the change after review

# TODO 4: True if the baseline should update to CANDIDATE_SCORES, else False.
should_update_baseline = None  # TODO: bool

# ---------------------------------------------------------------------------
# Part 5 -- Incident classification. Classify each of DispatchBrief's
# real historical incidents below as one of: "correctly_passed",
# "correctly_blocked", "correctly_escalated", or "floor_only_miss" (the
# Harrowgate-style mistake: a fixed absolute floor let a real baseline
# regression through because nothing compared against the prior
# baseline at all).
# ---------------------------------------------------------------------------
INCIDENTS = {
    "incident_1": "load_status exact-matched baseline in every case, and the judge field scored within its tolerance band -- the gate returned PASS and no human reviewed it.",
    "incident_2": "eta_variance_match dropped from a perfect baseline after a schema change, and the gate blocked the merge immediately with no judge involved.",
    "incident_3": "The handoff-note judge score dropped 19 points from baseline; the judge reported low confidence because that week's case mix was unusually varied, and the change was routed to a dispatch supervisor for a human call before merging.",
    "incident_4": "A year-old fixed floor of 55/100 was the only check in place. The handoff-note judge score fell from a baseline of 91 to 58 -- comfortably above the floor -- and the change merged automatically with no comparison to the prior baseline at all.",
}

# TODO 5: classify each incident above.
incident_classifications = {
    "incident_1": "",  # TODO
    "incident_2": "",  # TODO
    "incident_3": "",  # TODO
    "incident_4": "",  # TODO
}


# ===========================================================================
# Structural self-check -- do not need to edit anything below this line.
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
    print("DispatchBrief Regression-Gate Design -- Structural Self-Check")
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
