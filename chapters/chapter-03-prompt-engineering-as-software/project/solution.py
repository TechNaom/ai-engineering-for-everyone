"""
Chapter 3 Project: Version, Test, and Review a ClarityDraft Prompt Change
-- REFERENCE SOLUTION

See starter.py for the full scenario and instructions. This is one
complete, valid, well-reasoned response -- not the only correct answer
for the open-ended reasoning fields. Compare your own response's
reasoning quality against this one, not its exact wording. The
composition-coverage field (Part 3) has one objectively correct answer,
the same way the exercises' coverage-arithmetic task did.
"""

CLAIM_TYPES = ["auto", "home", "health", "liability"]
DISCLAIMER_CLAIM_TYPES = {"health", "liability"}

PROPOSED_CHANGE = (
    "Change the base template's tone instruction from 'Use precise, "
    "formal language' to 'Use warm, empathetic language that "
    "acknowledges the claimant's situation.' This instruction is "
    "composed into all four claim-type blocks via the shared base "
    "template, the same as ReplyForge's BASE_TONE in this chapter's "
    "own lesson hook."
)

# ---------------------------------------------------------------------------
# Part 1 -- Composition map
# ---------------------------------------------------------------------------
PROMPT_PIECES = {
    "base_tone_instruction": (
        "The base template's tone/register instruction -- the piece "
        "this proposed change edits."
    ),
    "base_format_rule": (
        "The base template's formatting rule (letter structure, "
        "greeting, sign-off)."
    ),
    "auto_claim_block": "The auto-claim category's own instruction block.",
    "home_claim_block": "The home-claim category's own instruction block.",
    "health_claim_block": (
        "The health-claim category's own instruction block, composed "
        "alongside the required privacy-handling disclaimer."
    ),
    "liability_claim_block": (
        "The liability-claim category's own instruction block, "
        "composed alongside the required 'not an admission of fault' "
        "disclaimer."
    ),
}

prompt_piece_classifications = {
    "base_tone_instruction": {
        "classification": "shared",
        "reason": (
            "Composed into all four claim-type blocks via BASE_TEMPLATE "
            "-- exactly the piece the proposed change touches."
        ),
    },
    "base_format_rule": {
        "classification": "shared",
        "reason": (
            "Also composed into all four claim-type blocks via the "
            "same base template, independent of the tone instruction."
        ),
    },
    "auto_claim_block": {
        "classification": "isolated",
        "reason": (
            "Only the auto category's compose() call includes this "
            "block; no other claim type references it."
        ),
    },
    "home_claim_block": {
        "classification": "isolated",
        "reason": (
            "Only the home category's compose() call includes this "
            "block; a change here cannot affect other claim types."
        ),
    },
    "health_claim_block": {
        "classification": "isolated",
        "reason": (
            "Only the health category's compose() call includes this "
            "block and its adjacent disclaimer; isolated from auto/home/"
            "liability."
        ),
    },
    "liability_claim_block": {
        "classification": "isolated",
        "reason": (
            "Only the liability category's compose() call includes "
            "this block and its adjacent disclaimer; isolated from the "
            "other three."
        ),
    },
}

# ---------------------------------------------------------------------------
# Part 2 -- Versioning metadata
# ---------------------------------------------------------------------------
VERSION_NAME = "base_tone_v5"
COMMIT_MESSAGE = (
    "Warm up base tone instruction per support-lead feedback on 'cold "
    "and bureaucratic' letters, ticket #HZB-2291. Composed into all "
    "four claim types; health and liability specifically re-tested "
    "against their disclaimer blocks before rollout."
)

# ---------------------------------------------------------------------------
# Part 3 -- Composition coverage (objectively correct: all 4 claim types,
# since the base template composes into every one of them)
# ---------------------------------------------------------------------------
composition_coverage = ["auto", "home", "health", "liability"]

# ---------------------------------------------------------------------------
# Part 4 -- Before/after test plan
# ---------------------------------------------------------------------------
test_plan = {
    "auto": {
        "regression_risk": False,
        "reason": (
            "No disclaimer or other guardrail-bearing text composed "
            "alongside the auto block, so a warmer tone has nothing "
            "load-bearing nearby to weaken -- still tested for "
            "coverage, but low expected risk."
        ),
    },
    "home": {
        "regression_risk": False,
        "reason": (
            "Same reasoning as auto: no disclaimer block composed in, "
            "so the tone change is expected to be a straightforward "
            "improvement here, matching ReplyForge's shipping_delay and "
            "sizing_fit categories in the lesson."
        ),
    },
    "health": {
        "regression_risk": True,
        "reason": (
            "The privacy-handling disclaimer is composed alongside "
            "this block; an instruction to sound 'warm and empathetic' "
            "could plausibly pressure the model to soften or paraphrase "
            "the required privacy notice into something less precise, "
            "the exact mechanism that broke ReplyForge's returns_refund "
            "category."
        ),
    },
    "liability": {
        "regression_risk": True,
        "reason": (
            "The 'not an admission of fault' disclaimer is composed "
            "alongside this block; 'warm and empathetic' language is "
            "especially likely to drift toward apologetic or "
            "fault-acknowledging phrasing here, which is a materially "
            "worse outcome for an insurer than ReplyForge's original "
            "incident."
        ),
    },
}

# ---------------------------------------------------------------------------
# Part 5 -- Diff-review findings
# ---------------------------------------------------------------------------
review_findings = {
    "health": (
        "Weakened-guardrail risk: the empathetic-tone instruction "
        "competes against a required, verbatim privacy-handling "
        "disclaimer composed into the same block. Reviewer should "
        "confirm the before/after check specifically verified the "
        "disclaimer's wording was not paraphrased or softened."
    ),
    "liability": (
        "Weakened-guardrail risk: 'warm, empathetic' language directly "
        "conflicts with the intent of a 'not an admission of fault' "
        "disclaimer. Reviewer should confirm the after-version letter "
        "does not contain apologetic language that could be read as "
        "an admission, and that the disclaimer sentence itself is "
        "verbatim."
    ),
}

# ---------------------------------------------------------------------------
# Part 6 -- Rollout sequence
# ---------------------------------------------------------------------------
rollout_sequence = [5, 20, 50, 100]


# ===========================================================================
# Structural self-check -- identical to starter.py.
# ===========================================================================

def check():
    checks = []

    all_pieces_classified = all(
        v.get("classification", "").strip().lower() in ("shared", "isolated")
        and len(v.get("reason", "").strip()) >= 15
        for v in prompt_piece_classifications.values()
    )
    checks.append((
        "All 6 prompt pieces classified (shared/isolated) with a real reason",
        all_pieces_classified and len(prompt_piece_classifications) == 6,
    ))

    checks.append((
        "Version name is present (3+ chars)",
        len(VERSION_NAME.strip()) >= 3,
    ))
    checks.append((
        "Commit message is descriptive (20+ chars)",
        len(COMMIT_MESSAGE.strip()) >= 20,
    ))

    checks.append((
        "Composition coverage lists exactly the 4 claim types (arithmetic check)",
        sorted(c.strip().lower() for c in composition_coverage) == sorted(CLAIM_TYPES),
    ))

    all_test_plan_filled = all(
        test_plan.get(ct, {}).get("regression_risk") in (True, False)
        and len(test_plan.get(ct, {}).get("reason", "").strip()) >= 15
        for ct in CLAIM_TYPES
    )
    checks.append((
        "Before/after test plan covers all 4 claim types with a real reason",
        all_test_plan_filled,
    ))

    real_findings = {
        ct: text for ct, text in review_findings.items()
        if len(str(text).strip()) >= 20
    }
    checks.append((
        "At least 2 real diff-review findings (20+ chars each)",
        len(real_findings) >= 2,
    ))

    valid_rollout = (
        len(rollout_sequence) >= 3
        and rollout_sequence == sorted(set(rollout_sequence))
        and len(rollout_sequence) == len(set(rollout_sequence))
        and rollout_sequence[0] <= 10
        and rollout_sequence[-1] == 100
    )
    checks.append((
        "Rollout sequence is strictly ascending, starts <=10%, ends at 100%",
        valid_rollout,
    ))

    return checks


def main():
    print("ClarityDraft Prompt-Change Review -- Structural Self-Check (REFERENCE SOLUTION)")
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
