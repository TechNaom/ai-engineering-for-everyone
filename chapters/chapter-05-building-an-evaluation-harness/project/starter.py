"""
Chapter 5 Project: Build the ReturnScout Golden-Set Evaluation Harness

THE BUSINESS SCENARIO

Cobalt Ridge Outdoor Gear is a fictional online outdoor-equipment
retailer. Its internal tool "ReturnScout" reads a customer's return
request (free-text description plus order metadata) and outputs three
things: return_reason (an enum: wrong_size, defective, changed_mind,
not_as_described, arrived_late), refund_eligibility (an enum:
full_refund, store_credit_only, deny), and a short customer-facing
explanation (free text) sent back to the customer. Downstream,
return_reason and refund_eligibility drive which warehouse and
finance workflow the return is routed into.

Nobody has ever built a real golden-set evaluation harness for
ReturnScout. Last quarter it processed 4,200 return requests, and
three real production failures have already surfaced from customer
complaints:

  1. A defective item request ("this jacket just doesn't work for
     me" -- ambiguous phrasing) was misclassified as changed_mind,
     wrongly denying a refund that should have been full.
  2. A not_as_described request, submitted 34 days after delivery,
     was granted a full refund, when policy specifies store-credit-
     only past the 30-day window.
  3. A batch of arrived_late requests tied to a specific holiday
     shipping delay was classified as changed_mind, because
     ReturnScout wasn't given the shipping-delay flag as context.

Engineering pulled a sample of candidate cases from real, anonymized
return requests to seed a proposed golden set. Your job is to apply
this chapter's full method to that sample and to ReturnScout's harness
design, end to end.

YOUR TASK

Fill in every TODO below:

  1. Golden-set curation -- for each candidate case in CANDIDATE_CASES,
     decide "include" or "exclude" from the golden set, with a real
     reason for each decision.
  2. Scoring-method classification -- for each of ReturnScout's checks,
     decide "deterministic" or "non_deterministic".
  3. Smoke-test design -- from the cases you included in Part 1, choose
     which ones should be marked as smoke-test canaries.
  4. Golden-set versioning decision -- Cobalt Ridge wants to add a new
     category, "gift_return" (a genuinely new enum value, for items
     received as gifts without a listed price). Decide whether this
     requires a new, named golden-set version, and write real
     versioning metadata for the change.
  5. Swappable model interface design -- for each harness component,
     decide whether it should change depending on which model_fn is
     plugged in, or stay fixed, shared infrastructure.
  6. Run-history persistence sketch -- fill in one example run-history
     record, in the append-only format this chapter's harness uses.

This is intentionally open-ended for the reasoning fields (there's more
than one defensible way to phrase a reason), so the script below runs a
STRUCTURAL self-check plus a small number of objectively checkable
facts about ReturnScout's real case distribution and known failure
history -- not one exact wording throughout.

How to run it:

    python3 starter.py

Then compare your reasoning against solution.py and self-grade with
RUBRIC.md.
"""

RETURN_REASONS = ["wrong_size", "defective", "changed_mind", "not_as_described", "arrived_late"]
REFUND_OUTCOMES = ["full_refund", "store_credit_only", "deny"]

# ---------------------------------------------------------------------------
# Part 1 -- Golden-set curation. Ten candidate cases pulled from real,
# anonymized ReturnScout traffic. Three of them (c4, c7, c9) reproduce
# ReturnScout's three known production failures and must be included
# regardless of category coverage. Two of them (c2, c10) are redundant
# duplicates of a case already covering that exact scenario shape.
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

# TODO 1: for each candidate case, decide "include" or "exclude" and give
# a real reason (15+ characters) tied to coverage or redundancy.
golden_set_decisions = {
    case_id: {"decision": "", "reason": ""}  # TODO
    for case_id in CANDIDATE_CASES
}

# ---------------------------------------------------------------------------
# Part 2 -- Scoring-method classification. Decide "deterministic" or
# "non_deterministic" for each of ReturnScout's checks.
# ---------------------------------------------------------------------------
RETURNSCOUT_CHECKS = {
    "check_return_reason_exact_match": "The predicted return_reason must exactly equal the golden label's return_reason string.",
    "check_refund_eligibility_exact_match": "The predicted refund_eligibility must exactly equal the golden label's refund_eligibility string.",
    "check_explanation_reads_naturally": "The customer-facing explanation should read as a natural, professional, empathetic paraphrase of the decision -- there's no single correct wording.",
    "check_case_id_regex": r"The returned case_id must match the pattern ^RS-\d{6}$.",
}

# TODO 2: fill in "deterministic" or "non_deterministic" for each check.
scoring_method_answers = {
    "check_return_reason_exact_match": "",     # TODO
    "check_refund_eligibility_exact_match": "", # TODO
    "check_explanation_reads_naturally": "",   # TODO
    "check_case_id_regex": "",                 # TODO
}

# ---------------------------------------------------------------------------
# Part 3 -- Smoke-test design. From the cases you marked "include" in
# Part 1, choose which ones should be marked as smoke-test canaries.
# Per this chapter's guidance, a smoke test should be a handful of fast
# cases including at least one from every previously-found failure mode.
# ---------------------------------------------------------------------------
smoke_case_ids = []  # TODO: list of case_id strings, a subset of your
                       # included Part 1 cases

# ---------------------------------------------------------------------------
# Part 4 -- Golden-set versioning decision. Cobalt Ridge wants to add a
# new category, "gift_return" (a genuinely new enum value). Decide
# whether this requires a new, named golden-set version, and write real
# versioning metadata for the change.
# ---------------------------------------------------------------------------
requires_new_golden_set_version = None  # TODO: True or False
GOLDEN_SET_VERSION_NAME = ""            # TODO: e.g. "returnscout_goldenset_v2" -- 3+ chars
GOLDEN_SET_COMMIT_MESSAGE = ""          # TODO: descriptive, 20+ characters, states what
                                          # changed and why (not "update golden set")

# ---------------------------------------------------------------------------
# Part 5 -- Swappable model interface design. For each harness
# component, decide whether it should CHANGE depending on which
# model_fn is plugged in (True) or stay FIXED as shared infrastructure
# (False).
# ---------------------------------------------------------------------------
HARNESS_COMPONENTS = {
    "model_fn_interface": "The function that actually produces a prediction for a given case (a fixture, a transcript lookup, or a live API call).",
    "golden_set_cases": "The list of golden-set cases and their expected outputs.",
    "scoring_function": "The function that compares a prediction to a golden case's expected output.",
    "history_log_format": "The append-only format used to persist each run's score with a version and timestamp.",
    "smoke_case_selection": "Which cases in the golden set are marked as smoke-test canaries.",
}

# TODO 5: fill in True (changes with model_fn) or False (fixed
# infrastructure) for each component.
swappable_interface_answers = {
    "model_fn_interface": None,    # TODO
    "golden_set_cases": None,      # TODO
    "scoring_function": None,      # TODO
    "history_log_format": None,    # TODO
    "smoke_case_selection": None,  # TODO
}

# ---------------------------------------------------------------------------
# Part 6 -- Run-history persistence sketch. Fill in one example
# run-history record, in the append-only format this chapter's harness
# uses: a version label, a timestamp, and an overall score between 0
# and 1.
# ---------------------------------------------------------------------------
run_history_record = {
    "version": "",        # TODO: str, 3+ chars, e.g. a golden-set or model version label
    "timestamp": None,    # TODO: a number (e.g. a unix timestamp)
    "overall_score": None,  # TODO: a float between 0.0 and 1.0
}


# ===========================================================================
# Structural self-check -- do not need to edit anything below this line.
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
    print("ReturnScout Evaluation Harness -- Structural Self-Check")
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
