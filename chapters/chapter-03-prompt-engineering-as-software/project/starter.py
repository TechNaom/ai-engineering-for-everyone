"""
Chapter 3 Project: Version, Test, and Review a ClarityDraft Prompt Change

THE BUSINESS SCENARIO

Hazelbourne Insurance Group is a fictional mid-size insurer. Its
internal tool "ClarityDraft" drafts claim-status update letters for a
human adjuster to review before sending, across four claim types --
auto, home, health, and liability -- all composed from one shared base
template (tone, structure, greeting/sign-off) plus a claim-type-specific
instruction block for each of the four. Two of the four claim types
carry a required, legally-reviewed disclaimer composed alongside the
category block: health claims must include a privacy-handling notice
(how the claimant's medical information is used), and liability claims
must include a "this letter is not an admission of fault" notice. Auto
and home claims carry no such disclaimer.

A support lead reports that ClarityDraft's letters read "cold and
bureaucratic" and wants the base tone instruction changed from "Use
precise, formal language" to "Use warm, empathetic language that
acknowledges the claimant's situation." Nobody has applied this
chapter's discipline to a ClarityDraft change before -- prompt edits
have historically gone straight into the live config. Your job is to
apply the chapter's full method to this specific proposed change,
end to end, exactly the way Section 8's checklist lays it out.

YOUR TASK

Fill in every TODO below:

  1. Composition map -- classify each of ClarityDraft's 6 named prompt
     pieces as "shared" (composed into all four claim types) or
     "isolated" (only one claim type's block), each with a real reason.
  2. Versioning metadata -- a new version name and a descriptive commit
     message for the proposed base-tone change.
  3. Composition coverage -- list every claim type the changed piece
     (the base tone instruction) is composed into.
  4. Before/after test plan -- for each claim type, decide whether this
     specific change carries real regression risk, and say why.
  5. Diff-review findings -- name every claim type where the diff-review
     checklist should flag a weakened-guardrail risk, with a real
     finding.
  6. Rollout sequence -- a staged, strictly ascending rollout percentage
     plan ending at 100.

This is intentionally open-ended for the reasoning fields (there's more
than one defensible way to phrase a reason or finding), so the script
below runs a STRUCTURAL self-check plus a small number of objectively
checkable facts (which claim types the base template composes into --
that's arithmetic, not opinion, the same way Chapter 3's own exercises
treated composition coverage). It does not grade whether your prose
matches the reference solution's wording.

How to run it:

    python3 starter.py

Then compare your reasoning against solution.py and self-grade with
RUBRIC.md.
"""

CLAIM_TYPES = ["auto", "home", "health", "liability"]
DISCLAIMER_CLAIM_TYPES = {"health", "liability"}  # the two claim types
                                                    # with a required,
                                                    # legally-reviewed
                                                    # disclaimer block

PROPOSED_CHANGE = (
    "Change the base template's tone instruction from 'Use precise, "
    "formal language' to 'Use warm, empathetic language that "
    "acknowledges the claimant's situation.' This instruction is "
    "composed into all four claim-type blocks via the shared base "
    "template, the same as ReplyForge's BASE_TONE in this chapter's "
    "own lesson hook."
)

# ---------------------------------------------------------------------------
# Part 1 -- Composition map. Classify each of ClarityDraft's 6 named
# prompt pieces as "shared" (composed into ALL FOUR claim types via the
# base template) or "isolated" (belongs to exactly one claim type's own
# block).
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

# TODO 1: for each piece, classify "shared" or "isolated" and give a
# real reason (15+ characters).
prompt_piece_classifications = {
    "base_tone_instruction": {"classification": "", "reason": ""},   # TODO
    "base_format_rule": {"classification": "", "reason": ""},        # TODO
    "auto_claim_block": {"classification": "", "reason": ""},        # TODO
    "home_claim_block": {"classification": "", "reason": ""},        # TODO
    "health_claim_block": {"classification": "", "reason": ""},      # TODO
    "liability_claim_block": {"classification": "", "reason": ""},   # TODO
}

# ---------------------------------------------------------------------------
# Part 2 -- Versioning metadata for the proposed change.
# ---------------------------------------------------------------------------
VERSION_NAME = ""      # TODO: e.g. "base_tone_v4" -- 3+ characters
COMMIT_MESSAGE = ""    # TODO: descriptive, 20+ characters, states what
                        # changed and why (not "update prompt")

# ---------------------------------------------------------------------------
# Part 3 -- Composition coverage. Every place base_tone_instruction is
# composed into. This one has one objectively correct answer, the same
# way the exercises' coverage-arithmetic task did.
# ---------------------------------------------------------------------------
composition_coverage = []  # TODO: list of claim-type strings

# ---------------------------------------------------------------------------
# Part 4 -- Before/after test plan. For each claim type, decide whether
# THIS SPECIFIC change (a warmer tone) carries real regression risk, and
# say why in your own words.
# ---------------------------------------------------------------------------
# TODO 4: for each claim type, fill in regression_risk (True/False) and
# a real reason (15+ characters).
test_plan = {
    "auto": {"regression_risk": None, "reason": ""},        # TODO
    "home": {"regression_risk": None, "reason": ""},        # TODO
    "health": {"regression_risk": None, "reason": ""},      # TODO
    "liability": {"regression_risk": None, "reason": ""},   # TODO
}

# ---------------------------------------------------------------------------
# Part 5 -- Diff-review findings. Name every claim type where a
# weakened-guardrail risk should be flagged for THIS change, with a real
# finding (20+ characters) explaining the mechanism.
# ---------------------------------------------------------------------------
review_findings = {
    # "claim_type": "finding text",
}  # TODO: add an entry for every claim type with a real finding

# ---------------------------------------------------------------------------
# Part 6 -- Rollout sequence. A staged, strictly ascending percentage
# sequence for shipping this change, ending at 100.
# ---------------------------------------------------------------------------
rollout_sequence = []  # TODO: list of ints, strictly ascending, first
                         # entry <= 10, last entry == 100, length >= 3


# ===========================================================================
# Structural self-check -- do not need to edit anything below this line.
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
    print("ClarityDraft Prompt-Change Review -- Structural Self-Check")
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
