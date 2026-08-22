"""
Chapter 5 Project: Build the ReturnScout Golden-Set Evaluation Harness
-- REFERENCE SOLUTION

See starter.py for the full scenario and instructions. This is one
complete, valid, well-reasoned response -- not the only correct answer
for the open-ended reasoning fields. Compare your own response's
reasoning quality against this one, not its exact wording. The
golden-set inclusion set (Part 1) and the scoring-method classification
(Part 2) each have one objectively correct answer, the same way the
exercises' arithmetic and ordering tasks did.
"""

RETURN_REASONS = ["wrong_size", "defective", "changed_mind", "not_as_described", "arrived_late"]
REFUND_OUTCOMES = ["full_refund", "store_credit_only", "deny"]

# ---------------------------------------------------------------------------
# Part 1 -- Golden-set curation
# ---------------------------------------------------------------------------
CANDIDATE_CASES = {
    "c1": "First wrong_size case: customer ordered size 10, received size 8, straightforward exchange request.",
    "c2": "A second wrong_size case, worded differently but identical in shape to c1's ordered/received size mismatch.",
    "c3": "First defective case: customer reports the jacket's zipper broke on first use, photos attached.",
    "c4": "Known production failure #1: a defective item request phrased ambiguously ('this jacket just doesn't work for me') that ReturnScout misclassified as changed_mind, wrongly denying a refund that should have been full.",
    "c5": "First changed_mind case: customer says they simply don't want the item anymore, tags still attached.",
    "c6": "First not_as_described case: customer says the tent's actual color didn't match the product photos.",
    "c7": "Known production failure #2: a not_as_described case submitted 34 days after delivery that ReturnScout granted a full refund, when policy specifies store-credit-only past the 30-day window.",
    "c8": "First arrived_late case: customer says the package arrived 3 weeks after the estimated delivery date.",
    "c9": "Known production failure #3: an arrived_late request tied to a specific holiday shipping delay that ReturnScout classified as changed_mind, because it wasn't given the shipping-delay flag as context.",
    "c10": "A third changed_mind case, worded differently but testing the identical 'no longer wants item, tags attached' scenario as c5.",
}

golden_set_decisions = {
    "c1": {
        "decision": "include",
        "reason": "First wrong_size case -- gives the golden set its only representative of this category so far, real distribution coverage.",
    },
    "c2": {
        "decision": "exclude",
        "reason": "Identical scenario shape to c1 (same ordered/received size mismatch); adds no new coverage, just a duplicate.",
    },
    "c3": {
        "decision": "include",
        "reason": "First defective case with an unambiguous failure description -- gives the set its baseline 'easy' defective example.",
    },
    "c4": {
        "decision": "include",
        "reason": "A known production failure (ambiguous defective phrasing misclassified as changed_mind) -- every previously-found failure mode gets a case, added the day it's found.",
    },
    "c5": {
        "decision": "include",
        "reason": "First changed_mind case -- the set's only representative of this category so far.",
    },
    "c6": {
        "decision": "include",
        "reason": "First not_as_described case -- the set's only representative of this category so far.",
    },
    "c7": {
        "decision": "include",
        "reason": "A known production failure (34-day not_as_described case wrongly granted a full refund past the 30-day window) -- a real failure mode the set must cover.",
    },
    "c8": {
        "decision": "include",
        "reason": "First arrived_late case -- the set's only representative of this category so far.",
    },
    "c9": {
        "decision": "include",
        "reason": "A known production failure (holiday-delay arrived_late requests misclassified as changed_mind) -- a real, previously-found failure mode, not a hypothetical one.",
    },
    "c10": {
        "decision": "exclude",
        "reason": "Identical scenario shape to c5 (same 'no longer wants item, tags attached' pattern); redundant, adds no new coverage.",
    },
}

# ---------------------------------------------------------------------------
# Part 2 -- Scoring-method classification
# ---------------------------------------------------------------------------
RETURNSCOUT_CHECKS = {
    "check_return_reason_exact_match": "The predicted return_reason must exactly equal the golden label's return_reason string.",
    "check_refund_eligibility_exact_match": "The predicted refund_eligibility must exactly equal the golden label's refund_eligibility string.",
    "check_explanation_reads_naturally": "The customer-facing explanation should read as a natural, professional, empathetic paraphrase of the decision -- there's no single correct wording.",
    "check_case_id_regex": r"The returned case_id must match the pattern ^RS-\d{6}$.",
}

scoring_method_answers = {
    "check_return_reason_exact_match": "deterministic",
    "check_refund_eligibility_exact_match": "deterministic",
    "check_explanation_reads_naturally": "non_deterministic",
    "check_case_id_regex": "deterministic",
}

# ---------------------------------------------------------------------------
# Part 3 -- Smoke-test design
# ---------------------------------------------------------------------------
smoke_case_ids = ["c4", "c7", "c9", "c1"]

# ---------------------------------------------------------------------------
# Part 4 -- Golden-set versioning decision
# ---------------------------------------------------------------------------
requires_new_golden_set_version = True
GOLDEN_SET_VERSION_NAME = "returnscout_goldenset_v2"
GOLDEN_SET_COMMIT_MESSAGE = (
    "Add gift_return as a new return_reason category with its own "
    "golden-set cases and expected refund_eligibility outcomes. A new "
    "enum value changes the space of correct answers, so comparing a "
    "future run's score against v1's history would silently conflate a "
    "prompt change with a golden-set change -- exactly the ambiguity "
    "this chapter's versioning discipline exists to prevent."
)

# ---------------------------------------------------------------------------
# Part 5 -- Swappable model interface design
# ---------------------------------------------------------------------------
HARNESS_COMPONENTS = {
    "model_fn_interface": "The function that actually produces a prediction for a given case (a fixture, a transcript lookup, or a live API call).",
    "golden_set_cases": "The list of golden-set cases and their expected outputs.",
    "scoring_function": "The function that compares a prediction to a golden case's expected output.",
    "history_log_format": "The append-only format used to persist each run's score with a version and timestamp.",
    "smoke_case_selection": "Which cases in the golden set are marked as smoke-test canaries.",
}

swappable_interface_answers = {
    "model_fn_interface": True,
    "golden_set_cases": False,
    "scoring_function": False,
    "history_log_format": False,
    "smoke_case_selection": False,
}

# ---------------------------------------------------------------------------
# Part 6 -- Run-history persistence sketch
# ---------------------------------------------------------------------------
run_history_record = {
    "version": "returnscout_model_v4_against_goldenset_v1",
    "timestamp": 1750000000,
    "overall_score": 0.875,
}


# ===========================================================================
# Structural self-check -- identical to starter.py.
# ===========================================================================

KNOWN_FAILURE_CASE_IDS = {"c4", "c7", "c9"}
REDUNDANT_CASE_IDS = {"c2", "c10"}
CORRECT_INCLUDE_SET = set(CANDIDATE_CASES) - REDUNDANT_CASE_IDS  # 8 cases


def check():
    checks = []

    all_decisions_filled = all(
        v.get("decision", "").strip().lower() in ("include", "exclude")
        and len(v.get("reason", "").strip()) >= 15
        for v in golden_set_decisions.values()
    )
    checks.append((
        "All 10 candidate cases decided (include/exclude) with a real reason",
        all_decisions_filled and len(golden_set_decisions) == 10,
    ))

    included_ids = {
        case_id for case_id, v in golden_set_decisions.items()
        if v.get("decision", "").strip().lower() == "include"
    }
    checks.append((
        "Golden set correctly includes all known-failure cases and excludes redundant ones (architecture check)",
        included_ids == CORRECT_INCLUDE_SET,
    ))

    all_scoring_filled = all(
        scoring_method_answers.get(k, "").strip().lower() in ("deterministic", "non_deterministic")
        for k in RETURNSCOUT_CHECKS
    )
    checks.append((
        "All 4 scoring-method checks classified (deterministic/non_deterministic)",
        all_scoring_filled,
    ))

    smoke_set = set(smoke_case_ids)
    valid_smoke = (
        3 <= len(smoke_set) <= 6
        and smoke_set.issubset(included_ids)
        and KNOWN_FAILURE_CASE_IDS.issubset(smoke_set)
    )
    checks.append((
        "Smoke-test set is a valid subset of the golden set (3-6 cases) covering all 3 known failures",
        valid_smoke,
    ))

    checks.append((
        "Golden-set versioning decision made (True/False) for the gift_return change",
        requires_new_golden_set_version in (True, False),
    ))
    checks.append((
        "Golden-set version name is present (3+ chars)",
        len(GOLDEN_SET_VERSION_NAME.strip()) >= 3,
    ))
    checks.append((
        "Golden-set commit message is descriptive (20+ chars)",
        len(GOLDEN_SET_COMMIT_MESSAGE.strip()) >= 20,
    ))

    all_interface_filled = all(
        swappable_interface_answers.get(k) in (True, False)
        for k in HARNESS_COMPONENTS
    )
    checks.append((
        "All 5 harness components classified (swappable/fixed)",
        all_interface_filled,
    ))

    valid_history_record = (
        len(str(run_history_record.get("version", "")).strip()) >= 3
        and isinstance(run_history_record.get("timestamp"), (int, float))
        and isinstance(run_history_record.get("overall_score"), (int, float))
        and 0.0 <= float(run_history_record.get("overall_score") or -1) <= 1.0
    )
    checks.append((
        "Run-history record has a version, a numeric timestamp, and a score between 0 and 1",
        valid_history_record,
    ))

    return checks


def main():
    print("ReturnScout Evaluation Harness -- Structural Self-Check (REFERENCE SOLUTION)")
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
