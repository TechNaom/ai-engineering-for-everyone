# Chapter 4 Project: Design and Version a Contract Change for ExpenseGuard

This project is the second real, gradeable checkpoint in Module 2's
project arc (the curriculum map's "define and validate a
structured-output contract" lab, part of the prompt-versioning +
contract-design exam completing this module — see
`../../../assessments/written-exams/module-2-prompt-versioning-and-contract-design-exam.md`).
It has you apply
this chapter's full contract-design method — classify fields, version
the contract, name every real consumer, plan business-rule validation,
identify malformed-output failure modes, and ship progressively — to one
concrete, specified schema change on a system you haven't seen before.

## The scenario

Wrenfield Data Systems is a fictional mid-size software company. Its
internal tool "ExpenseGuard" drafts expense-reimbursement submissions,
which it submits by calling a `submit_expense` tool against Wrenfield's
finance system. The schema has six fields today. Finance wants to add a
new category, `client_entertainment`, with a compliance requirement no
other category has: every submission in that category must list
attendees — a field that should be required only when
`category == client_entertainment`, something a strict-mode JSON
schema's `required` array cannot express on its own.

## The task

Using `starter.py`, produce:

1. **A field classification** — classify all 7 named schema pieces as
   `strict_required` (a plain type/presence rule) or `business_rule` (a
   conditional requirement needing a separate validation layer), each
   with a real reason.
2. **Versioning metadata** — a real version name and a descriptive
   commit message for the proposed change.
3. **Consumer coverage** — every real system that must be updated
   together. This one has a single objectively correct answer, checked
   automatically.
4. **A business-rule validation plan** — for each of the six categories,
   decide whether this specific change needs a business-rule check for
   that category, and say why.
5. **Malformed-output findings** — at least two concrete, plausible
   failure modes this exact change could cause if shipped carelessly.
6. **A rollout sequence** — a staged, strictly ascending percentage plan.

## Why this project, not something more open-ended

Chapter 1's project had you diagnose an existing system's stack gaps.
Chapter 2's project had you design a new system's architecture from a
business requirement. Chapter 3's project had you version, test, and
review one specific prompt change end to end. This project asks the
Chapter 4-specific version of that same question — not "how do I change
this prompt safely," but "how do I change this *contract* safely, given
that it's consumed by more than one system that has to move together" —
the specific skill this chapter's lesson built, applied by you to a
system the lesson never showed you the answer for.

## How to run it

```bash
python3 starter.py
```

Most of this task is open-ended (there's more than one defensible way
to phrase a reason or finding), so the script runs a **structural
self-check**: are all 7 fields classified with real reasons, is the
versioning metadata present and descriptive, does the consumer-coverage
list exactly match ExpenseGuard's real architecture (a fact, not an
opinion), does the validation plan cover all six categories with real
reasons, are there at least two real malformed-output findings, and is
the rollout sequence a valid strictly-ascending plan. It does not grade
whether your specific prose matches the reference solution's wording.

## How to check your work for real

1. Run the structural self-check above until it passes.
2. Compare your full response against `solution.py` — not to match its
   exact wording, but to check whether your reasoning is comparably
   concrete, whether you correctly identified `attendees` as the one
   field needing a business-rule layer (not a schema `required` rule),
   and whether your findings name the actual mechanism (two consumers
   that can drift out of sync on a conditional requirement), not a
   generic restatement.
3. Self-grade against `RUBRIC.md`.

## Files

- `starter.py` — the scenario, your response template, and the
  self-check.
- `solution.py` — one complete, valid reference response.
- `RUBRIC.md` — the grading criteria.
- `index.html` — the styled project page (same content as this file,
  for browser reading).
