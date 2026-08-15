"""
Chapter 4 Project: Design and Version a Contract Change for ExpenseGuard

THE BUSINESS SCENARIO

Wrenfield Data Systems is a fictional mid-size software company. Its
internal tool "ExpenseGuard" drafts expense-reimbursement submissions
for an employee, which it submits by calling a submit_expense
tool/function against Wrenfield's finance system. The current schema
has six fields: employee_id, amount, currency, category (an enum:
travel, meals, software, office_supplies, other), receipt_id (nullable
-- not every expense has a receipt), and cost_center.

Finance wants to add a new category, "client_entertainment," for
client-facing meals and events -- but this category has a compliance
requirement the other five don't: every client_entertainment expense
must list the attendees (a non-empty list of names). No other category
requires this field at all. Nobody has applied this chapter's contract
discipline to an ExpenseGuard schema change before -- schema edits have
historically gone straight into the tool definition with no check on
whether the finance system's own validator was updated to match.

YOUR TASK

Fill in every TODO below:

  1. Field classification -- classify each of ExpenseGuard's 7 named
     schema pieces (6 existing fields plus the new attendees field) as
     "strict_required" (must always be in the schema's required array,
     enforceable as a pure type/shape rule) or "business_rule" (a
     conditional requirement -- like "attendees is required only when
     category is client_entertainment" -- that a strict-mode JSON
     schema's required array cannot express on its own and needs a
     separate business-rule validation layer), each with a real reason.
  2. Versioning metadata -- a new version name and a descriptive commit
     message for the proposed schema change.
  3. Consumer coverage -- list every real system that must be updated
     together for this change to be safe. This one has a single
     objectively correct answer, the same way the exercises' retry-
     budget and required-field arithmetic tasks did.
  4. Business-rule validation plan -- for each of the six categories
     (five existing plus client_entertainment), decide whether THIS
     specific change (the new attendees requirement) needs a
     business-rule check for that category, and say why.
  5. Malformed-output findings -- name at least two concrete, plausible
     failure modes this exact change could cause if shipped without a
     business-rule layer, with a real finding for each.
  6. Rollout sequence -- a staged, strictly ascending rollout percentage
     plan ending at 100.

This is intentionally open-ended for the reasoning fields (there's more
than one defensible way to phrase a reason or finding), so the script
below runs a STRUCTURAL self-check plus a small number of objectively
checkable facts (which systems must be updated together -- that's a
fact about ExpenseGuard's real architecture, not opinion). It does not
grade whether your prose matches the reference solution's wording.

How to run it:

    python3 starter.py

Then compare your reasoning against solution.py and self-grade with
RUBRIC.md.
"""

EXPENSE_CATEGORIES = ["travel", "meals", "software", "office_supplies", "other", "client_entertainment"]
REAL_CONSUMERS = {"expenseguard_tool_schema", "finance_validator"}  # every system
                                                                      # that must accept
                                                                      # submit_expense args

PROPOSED_CHANGE = (
    "Add 'client_entertainment' as a new category enum value, and add a "
    "new 'attendees' field (a non-empty list of names) that is required "
    "ONLY when category is client_entertainment -- no other category "
    "uses this field at all. This mirrors Gladstone's own "
    "relationship-enum change in this chapter's lesson hook: a schema "
    "widening that must be matched, in the same versioned change, by "
    "every real consumer of the schema."
)

# ---------------------------------------------------------------------------
# Part 1 -- Field classification. Classify each of ExpenseGuard's 7 named
# schema pieces as "strict_required" (always required, a pure type rule)
# or "business_rule" (a conditional requirement a strict-mode schema's
# required array can't express -- needs a separate validation layer).
# ---------------------------------------------------------------------------
SCHEMA_FIELDS = {
    "employee_id": "The employee submitting the expense. Present on every submission.",
    "amount": "The expense amount. Present on every submission.",
    "currency": "The currency code for amount. Present on every submission.",
    "category": "The expense category enum, now including client_entertainment. Present on every submission.",
    "receipt_id": "A nullable receipt reference -- not every expense has one, modeled as an explicit nullable type.",
    "cost_center": "The cost center to charge. Present on every submission.",
    "attendees": (
        "A non-empty list of attendee names, required ONLY for "
        "client_entertainment expenses -- no other category needs it."
    ),
}

# TODO 1: for each field, classify "strict_required" or "business_rule"
# and give a real reason (15+ characters).
field_classifications = {
    "employee_id": {"classification": "", "reason": ""},  # TODO
    "amount": {"classification": "", "reason": ""},        # TODO
    "currency": {"classification": "", "reason": ""},      # TODO
    "category": {"classification": "", "reason": ""},      # TODO
    "receipt_id": {"classification": "", "reason": ""},    # TODO
    "cost_center": {"classification": "", "reason": ""},   # TODO
    "attendees": {"classification": "", "reason": ""},     # TODO
}

# ---------------------------------------------------------------------------
# Part 2 -- Versioning metadata for the proposed change.
# ---------------------------------------------------------------------------
VERSION_NAME = ""      # TODO: e.g. "submit_expense_v3" -- 3+ characters
COMMIT_MESSAGE = ""    # TODO: descriptive, 20+ characters, states what
                        # changed and why (not "update schema")

# ---------------------------------------------------------------------------
# Part 3 -- Consumer coverage. Every real system that must be updated
# together for this change to be safe. This one has one objectively
# correct answer (ExpenseGuard's real architecture has exactly two
# consumers of this schema), the same way the exercises' arithmetic
# tasks did.
# ---------------------------------------------------------------------------
consumer_coverage = []  # TODO: list of consumer-name strings

# ---------------------------------------------------------------------------
# Part 4 -- Business-rule validation plan. For each category, decide
# whether THIS SPECIFIC change (the new conditional attendees
# requirement) needs a business-rule check for that category, and say
# why in your own words.
# ---------------------------------------------------------------------------
# TODO 4: for each category, fill in needs_business_rule_check
# (True/False) and a real reason (15+ characters).
validation_plan = {
    "travel": {"needs_business_rule_check": None, "reason": ""},              # TODO
    "meals": {"needs_business_rule_check": None, "reason": ""},               # TODO
    "software": {"needs_business_rule_check": None, "reason": ""},            # TODO
    "office_supplies": {"needs_business_rule_check": None, "reason": ""},     # TODO
    "other": {"needs_business_rule_check": None, "reason": ""},               # TODO
    "client_entertainment": {"needs_business_rule_check": None, "reason": ""}, # TODO
}

# ---------------------------------------------------------------------------
# Part 5 -- Malformed-output findings. Name at least two concrete,
# plausible failure modes this exact change could cause if shipped
# without a business-rule layer, each with a real finding (20+ chars)
# explaining the mechanism.
# ---------------------------------------------------------------------------
malformed_output_findings = {
    # "finding_id": "finding text",
}  # TODO: add at least 2 entries with real findings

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

    all_fields_classified = all(
        v.get("classification", "").strip().lower() in ("strict_required", "business_rule")
        and len(v.get("reason", "").strip()) >= 15
        for v in field_classifications.values()
    )
    checks.append((
        "All 7 schema fields classified (strict_required/business_rule) with a real reason",
        all_fields_classified and len(field_classifications) == 7,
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
        "Consumer coverage lists exactly the 2 real consumers (architecture check)",
        set(c.strip().lower() for c in consumer_coverage) == REAL_CONSUMERS,
    ))

    all_validation_plan_filled = all(
        validation_plan.get(cat, {}).get("needs_business_rule_check") in (True, False)
        and len(validation_plan.get(cat, {}).get("reason", "").strip()) >= 15
        for cat in EXPENSE_CATEGORIES
    )
    checks.append((
        "Business-rule validation plan covers all 6 categories with a real reason",
        all_validation_plan_filled,
    ))

    real_findings = {
        k: text for k, text in malformed_output_findings.items()
        if len(str(text).strip()) >= 20
    }
    checks.append((
        "At least 2 real malformed-output findings (20+ chars each)",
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
    print("ExpenseGuard Contract-Change Review -- Structural Self-Check")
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
