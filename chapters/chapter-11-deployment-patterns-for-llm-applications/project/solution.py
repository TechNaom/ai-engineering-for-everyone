"""
Chapter 11 Project: Design Vellcross Pharmacy Network's Deployment Plan for RefillNote

See README.md for the full scenario. Fill in every TODO below, then run:

    python3 starter.py

to see a structural self-check. This checks completeness and the facts
about RefillNote's fixture data and incident history that have one
objectively correct answer (the same way Chapter 10's project checked its
reliability arithmetic and incident classifications) -- it does not grade
the open-ended reasoning prose in Parts 1 and 4. Compare your full
response against solution.py, then self-grade against RUBRIC.md.
"""

# ---------------------------------------------------------------------------
# Part 1 -- Deployment-stage design plan. RefillNote has three components.
# For each, choose a stage_type ("shadow_then_canary", "canary_only", or
# "full_rollout_direct") and give a real reason (20+ characters) naming
# what makes that component the kind of component it is.
# ---------------------------------------------------------------------------
REFILLNOTE_COMPONENTS = {
    "patient_chat_widget": "A brand-new phrasing approach for the real-time chat widget patients use to ask about refill status and drug-interaction questions -- responses are shown live to the patient with no pharmacist review in between, and the phrasing logic has never run against real patient traffic in any form.",
    "pharmacist_flag_summary": "A refinement to the drug-interaction flag summary shown to a pharmacist before they act -- reuses a phrasing pattern already shadow-tested and canaried successfully for the patient_chat_widget six weeks earlier, and every flag is reviewed by a licensed pharmacist before it ever reaches a patient.",
    "disclaimer_footer_typo_fix": "A single-character typo fix in a static disclaimer footer string ('recieve' to 'receive'), already peer-reviewed, with no change to any logic, phrasing pattern, or model behavior of any kind.",
}

# TODO 1: fill in stage_type and reasoning for each component.
deployment_design_plan = {
    "patient_chat_widget": {
        "stage_type": "shadow_then_canary",
        "reasoning": "A genuinely new, never-tested phrasing approach reaching patients directly and live, with no human review step before exposure -- shadowing it first catches a correctness or formatting break with zero patient exposure, and only then does a small real canary slice answer the separate question of how real patients actually respond to it.",
    },
    "pharmacist_flag_summary": {
        "stage_type": "canary_only",
        "reasoning": "Reuses a phrasing pattern already proven safe in shadow and canary for a different component, and every output is reviewed by a licensed pharmacist before it can affect a patient -- the correctness-break risk shadowing exists to catch is already substantially reduced, so a real but smaller canary slice is the proportionate next stage, not a full repeat of shadowing from zero.",
    },
    "disclaimer_footer_typo_fix": {
        "stage_type": "full_rollout_direct",
        "reasoning": "A reviewed, non-behavioral text correction with zero logic or phrasing-pattern change -- there is no new behavior for a shadow run or a canary slice to observe, so staging it serves no purpose a code review hasn't already served.",
    },
}

# ---------------------------------------------------------------------------
# Part 2 -- Canary computation. Use canary_decision() (already implemented)
# to compute the real promote/hold/rollback outcome for
# patient_chat_widget's canary: sample_size=400, min_sample_size=300,
# error_count=10, baseline_error_rate=0.01, canary_p95_ms=680,
# baseline_p95_ms=500.
# ---------------------------------------------------------------------------
def canary_decision(sample_size, min_sample_size, error_count, baseline_error_rate,
                     canary_p95_ms, baseline_p95_ms,
                     error_rate_multiplier=2.0, latency_regression_ratio=1.3):
    if sample_size < min_sample_size:
        return "hold"
    canary_error_rate = error_count / sample_size
    error_ceiling = baseline_error_rate * error_rate_multiplier
    latency_ceiling = baseline_p95_ms * latency_regression_ratio
    if canary_error_rate > error_ceiling or canary_p95_ms > latency_ceiling:
        return "rollback"
    if canary_error_rate <= baseline_error_rate and canary_p95_ms <= baseline_p95_ms * 1.1:
        return "promote"
    return "hold"


# TODO 2a: call canary_decision() with the parameters described above.
patient_chat_widget_canary_outcome = canary_decision(400, 300, 10, 0.01, 680, 500)

# TODO 2b: a real, descriptive finding (20+ characters) explaining WHY the
# canary produced this outcome -- name both the error-rate and latency
# numbers, not just the final word.
canary_finding = (
    "The candidate phrasing's canary error rate (2.5%, from 10 errors in 400 "
    "requests) is over twice the 1% baseline, and its p95 latency (680ms) is "
    "also past the 650ms rollback ceiling (1.3x the 500ms baseline) -- either "
    "signal alone would justify a rollback, and both firing together makes "
    "this an unambiguous case, not a borderline hold."
)

# ---------------------------------------------------------------------------
# Part 3 -- Rollback-restorability check. Use rollback_restorability()
# (already implemented) to determine whether patient_chat_widget's own
# deploy state is cleanly restorable: its phrasing template lives in a
# file that also holds the routing rule for which patient segments see
# the new phrasing (structural_state_bundled_with_config=True), and the
# previous routing values were NOT kept in version history before this
# change (previous_values_versioned=False).
# ---------------------------------------------------------------------------
def rollback_restorability(structural_state_bundled_with_config, previous_values_versioned):
    """A revert is only guaranteed to restore everything a change touched
    if either (a) no structural/routing state is bundled into the same
    config surface as the simple value being changed, or (b) it is, but
    every previous value was actually kept in version history to revert
    to. Bundled structural state with no versioned history is exactly
    RecapCast's own gap from the lesson."""
    if structural_state_bundled_with_config and not previous_values_versioned:
        return "not_cleanly_restorable"
    return "cleanly_restorable"


# TODO 3: call rollback_restorability() with the parameters described above.
patient_chat_widget_rollback_restorability = rollback_restorability(True, False)

# ---------------------------------------------------------------------------
# Part 4 -- Staging-investment judgment. disclaimer_footer_typo_fix
# (confirmed in Part 1) is a reviewed, non-behavioral text correction.
# Given that, is running it through the SAME shadow-then-canary staging
# used for patient_chat_widget actually a good use of engineering time?
# Answer True (yes, stage it the same way) or False (no, staging's core
# value doesn't apply here), and give a real reason (20+ characters).
# ---------------------------------------------------------------------------
should_stage_typo_fix_like_chat_widget = False
typo_fix_staging_reasoning = (
    "Shadowing and canarying exist to observe how a real behavior change "
    "performs against real traffic before full exposure -- a reviewed, "
    "non-behavioral typo fix has no new behavior for either stage to "
    "observe, so staging it the same way adds real deploy-pipeline latency "
    "and engineering overhead for a risk that doesn't exist here."
)

# ---------------------------------------------------------------------------
# Part 5 -- Incident classification. Classify each of RefillNote's real
# historical incidents below as one of: "shadow_correctly_caught_a_break",
# "canary_correctly_limited_exposure", "rollback_gap_from_bundled_config",
# or "output_already_delivered_uncorrectable".
# ---------------------------------------------------------------------------
INCIDENTS = {
    "incident_1": "A shadow run for a new dosage-reminder phrasing surfaced a real formatting mismatch against 40% of shadowed requests, before a single patient ever saw the new phrasing -- the change was fixed and re-shadowed before any canary stage began.",
    "incident_2": "A canary running at 5% of patient_chat_widget traffic caught an elevated error rate within its first measured window; the bad version had reached only that 5% slice before being rolled back, instead of every patient using the chat widget that day.",
    "incident_3": "A change to the pharmacist_flag_summary component bundled a new escalation-routing rule into the same config file as a simple wording tweak; when the wording tweak needed to be reverted, the escalation-routing rule reverted with it and silently disabled a real safety escalation path for two hours before anyone noticed.",
    "incident_4": "A chat widget response containing an incorrect refill-timing estimate was shown to a patient live, before an error in the underlying data feed was caught and fixed. The patient had already read and acted on the incorrect estimate by the time the fix shipped.",
}

# TODO 5: classify each incident above.
incident_classifications = {
    "incident_1": "shadow_correctly_caught_a_break",
    "incident_2": "canary_correctly_limited_exposure",
    "incident_3": "rollback_gap_from_bundled_config",
    "incident_4": "output_already_delivered_uncorrectable",
}


# ===========================================================================
# Structural self-check -- do not need to edit anything below this line.
# ===========================================================================

VALID_STAGE_TYPES = {"shadow_then_canary", "canary_only", "full_rollout_direct"}
CORRECT_STAGE_TYPES = {
    "patient_chat_widget": "shadow_then_canary",
    "pharmacist_flag_summary": "canary_only",
    "disclaimer_footer_typo_fix": "full_rollout_direct",
}

VALID_INCIDENT_TYPES = {
    "shadow_correctly_caught_a_break", "canary_correctly_limited_exposure",
    "rollback_gap_from_bundled_config", "output_already_delivered_uncorrectable",
}
CORRECT_INCIDENT_ANSWERS = {
    "incident_1": "shadow_correctly_caught_a_break",
    "incident_2": "canary_correctly_limited_exposure",
    "incident_3": "rollback_gap_from_bundled_config",
    "incident_4": "output_already_delivered_uncorrectable",
}


def check():
    checks = []

    plan_complete = all(
        deployment_design_plan.get(c, {}).get("stage_type") in VALID_STAGE_TYPES
        and len(str(deployment_design_plan.get(c, {}).get("reasoning", "")).strip()) >= 20
        for c in REFILLNOTE_COMPONENTS
    )
    checks.append((
        "All 3 components have a valid stage_type and real reasoning (20+ chars)",
        plan_complete,
    ))
    plan_correct = all(
        deployment_design_plan.get(c, {}).get("stage_type") == v
        for c, v in CORRECT_STAGE_TYPES.items()
    )
    checks.append((
        "All 3 stage types correctly assigned (architecture check)",
        plan_correct,
    ))

    expected_outcome = canary_decision(400, 300, 10, 0.01, 680, 500)
    checks.append((
        "patient_chat_widget_canary_outcome correctly computed",
        patient_chat_widget_canary_outcome == expected_outcome,
    ))
    checks.append((
        "canary_finding is a real, descriptive note (20+ chars), not a placeholder",
        len(canary_finding.strip()) >= 20,
    ))

    expected_restorability = rollback_restorability(True, False)
    checks.append((
        "patient_chat_widget_rollback_restorability correctly computed",
        patient_chat_widget_rollback_restorability == expected_restorability,
    ))

    checks.append((
        "should_stage_typo_fix_like_chat_widget is correctly False for this reviewed, non-behavioral change",
        should_stage_typo_fix_like_chat_widget is False,
    ))
    checks.append((
        "typo_fix_staging_reasoning is a real, descriptive note (20+ chars), not a placeholder",
        len(typo_fix_staging_reasoning.strip()) >= 20,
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
    print("RefillNote Deployment-Pattern Design -- Structural Self-Check")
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
