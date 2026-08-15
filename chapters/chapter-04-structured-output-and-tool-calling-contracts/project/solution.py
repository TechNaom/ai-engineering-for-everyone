"""
Chapter 4 Project: Design and Version a Contract Change for ExpenseGuard
-- REFERENCE SOLUTION

See starter.py for the full scenario and instructions. This is one
complete, valid, well-reasoned response -- not the only correct answer
for the open-ended reasoning fields. Compare your own response's
reasoning quality against this one, not its exact wording. The
consumer-coverage field (Part 3) has one objectively correct answer,
the same way the exercises' arithmetic tasks did.
"""

EXPENSE_CATEGORIES = ["travel", "meals", "software", "office_supplies", "other", "client_entertainment"]
REAL_CONSUMERS = {"expenseguard_tool_schema", "finance_validator"}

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
# Part 1 -- Field classification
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

field_classifications = {
    "employee_id": {
        "classification": "strict_required",
        "reason": "Present and non-null on every submission regardless of category; a pure type/presence rule the schema's required array can express directly.",
    },
    "amount": {
        "classification": "strict_required",
        "reason": "Every expense has an amount; no conditional logic needed, so it belongs in the schema's required array as a plain type rule.",
    },
    "currency": {
        "classification": "strict_required",
        "reason": "Every expense has a currency code regardless of category; a straightforward always-required field.",
    },
    "category": {
        "classification": "strict_required",
        "reason": "Every submission must name a category, including the new client_entertainment value; always present, so it's a plain required enum field.",
    },
    "receipt_id": {
        "classification": "strict_required",
        "reason": "Modeled as an explicit nullable type (string or null) and still listed in required per strict-mode rules -- 'optional' is expressed as nullable, not as absent from required.",
    },
    "cost_center": {
        "classification": "strict_required",
        "reason": "Charged on every expense regardless of category; a plain always-present field.",
    },
    "attendees": {
        "classification": "business_rule",
        "reason": "Required only when category equals client_entertainment -- a conditional cross-field rule a strict-mode schema's required array cannot express on its own; needs a dedicated business-rule validation layer, exactly the gap this chapter's Section 6 describes.",
    },
}

# ---------------------------------------------------------------------------
# Part 2 -- Versioning metadata
# ---------------------------------------------------------------------------
VERSION_NAME = "submit_expense_v3"
COMMIT_MESSAGE = (
    "Add client_entertainment category and conditional attendees field "
    "per Finance's compliance requirement, ticket #WRN-1187. Both "
    "expenseguard_tool_schema and finance_validator updated together in "
    "this change; attendees enforced via a new business-rule check, not "
    "the schema's required array, since it's conditional on category."
)

# ---------------------------------------------------------------------------
# Part 3 -- Consumer coverage (objectively correct: exactly the 2 real
# consumers of this schema in ExpenseGuard's architecture)
# ---------------------------------------------------------------------------
consumer_coverage = ["expenseguard_tool_schema", "finance_validator"]

# ---------------------------------------------------------------------------
# Part 4 -- Business-rule validation plan
# ---------------------------------------------------------------------------
validation_plan = {
    "travel": {
        "needs_business_rule_check": False,
        "reason": "Travel expenses never require attendees; the business-rule layer should simply not apply the attendees check for this category.",
    },
    "meals": {
        "needs_business_rule_check": False,
        "reason": "Ordinary (non-client-facing) meals don't require attendees under this change; no check needed here.",
    },
    "software": {
        "needs_business_rule_check": False,
        "reason": "Software purchases have no attendees concept at all; not affected by this change.",
    },
    "office_supplies": {
        "needs_business_rule_check": False,
        "reason": "Office supplies have no attendees concept; not affected by this change.",
    },
    "other": {
        "needs_business_rule_check": False,
        "reason": "The 'other' category is unaffected by the new conditional rule since it is specific to client_entertainment only.",
    },
    "client_entertainment": {
        "needs_business_rule_check": True,
        "reason": "This is the one category where the new conditional requirement applies -- the business-rule layer must reject a client_entertainment submission with a missing or empty attendees list, since the schema's required array alone cannot express this per-category condition.",
    },
}

# ---------------------------------------------------------------------------
# Part 5 -- Malformed-output findings
# ---------------------------------------------------------------------------
malformed_output_findings = {
    "missing_attendees_silently_accepted": (
        "If finance_validator isn't updated in the same change as the "
        "tool schema, a client_entertainment submission with no "
        "attendees list could be schema-valid (attendees not in the "
        "strict-required array) yet silently accepted by finance, "
        "the exact Gladstone-shaped gap of one consumer enforcing a "
        "rule the other doesn't know about."
    ),
    "existing_categories_defaulted_with_empty_attendees": (
        "If a developer implements the new field carelessly, older "
        "client code might start sending an empty attendees list on "
        "non-client_entertainment categories 'just in case,' which "
        "should be explicitly allowed (or explicitly rejected) rather "
        "than left as undefined behavior that differs by category."
    ),
}

# ---------------------------------------------------------------------------
# Part 6 -- Rollout sequence
# ---------------------------------------------------------------------------
rollout_sequence = [5, 25, 50, 100]


# ===========================================================================
# Structural self-check -- identical to starter.py.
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
    print("ExpenseGuard Contract-Change Review -- Structural Self-Check (REFERENCE SOLUTION)")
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
