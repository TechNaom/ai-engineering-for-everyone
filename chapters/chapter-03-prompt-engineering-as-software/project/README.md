# Chapter 3 Project: Version, Test, and Review a ClarityDraft Prompt Change

This project is the first real, gradeable checkpoint in Module 2's
project arc (the curriculum map's "template and version-control a
production prompt" lab, part of the prompt-versioning + contract-design
exam that completes after Chapter 4). It has you apply this chapter's
full six-step method — never edit live, compose from named pieces,
identify every composition site, run a before/after check, get a diff
review, ship progressively — to one concrete, specified prompt change on
a system you haven't seen before.

## The scenario

Hazelbourne Insurance Group is a fictional mid-size insurer. Its
internal tool "ClarityDraft" drafts claim-status update letters for a
human adjuster to review before sending, across four claim types — auto,
home, health, and liability — composed from one shared base template
plus a claim-type-specific block for each. Health and liability claims
each carry a required, legally-reviewed disclaimer composed alongside
their category block; auto and home do not. A support lead wants the
base tone instruction changed from "precise, formal" to "warm,
empathetic" — the same shape of change, and the same real risk, as this
chapter's own ReplyForge hook.

## The task

Using `starter.py`, produce:

1. **A composition map** — classify all 6 named prompt pieces as shared
   (composed into all four claim types) or isolated, each with a real
   reason.
2. **Versioning metadata** — a real version name and a descriptive
   commit message for the proposed change.
3. **Composition coverage** — every claim type the changed piece
   (base tone) is composed into. This one has a single objectively
   correct answer, checked automatically.
4. **A before/after test plan** — for each of the four claim types,
   decide whether this specific change carries real regression risk and
   say why.
5. **Diff-review findings** — name every claim type where a
   weakened-guardrail risk should be flagged, with a real finding.
6. **A rollout sequence** — a staged, strictly ascending percentage plan.

## Why this project, not something more open-ended

Chapter 1's project had you diagnose an existing system's stack gaps.
Chapter 2's project had you design a new system's architecture from a
business requirement. This project asks a third, distinct kind of
question — not "what's wrong" or "how should this be built," but "walk
me through actually shipping this one change safely" — the specific
skill this chapter's lesson built, applied by you to a system the
lesson never showed you the answer for.

## How to run it

```bash
python3 starter.py
```

Most of this task is open-ended (there's more than one defensible way
to phrase a reason or a finding), so the script runs a **structural
self-check**: are all 6 pieces classified with real reasons, is the
versioning metadata present and descriptive, does the composition-
coverage list exactly match the objectively correct answer (arithmetic,
not opinion), does the test plan cover all four claim types with real
reasons, are there at least two real diff-review findings, and is the
rollout sequence a valid strictly-ascending plan. It does not grade
whether your specific prose matches the reference solution's wording.

## How to check your work for real

1. Run the structural self-check above until it passes.
2. Compare your full response against `solution.py` — not to match its
   exact wording, but to check whether your reasoning is comparably
   concrete, whether you correctly identified health and liability as
   the two claim types carrying real regression risk (their disclaimer
   blocks), and whether your diff-review findings name the actual
   mechanism (a warmer tone competing against required, verbatim
   guardrail text), not a generic restatement.
3. Self-grade against `RUBRIC.md`.

## Files

- `starter.py` — the scenario, your response template, and the
  self-check.
- `solution.py` — one complete, valid reference response.
- `RUBRIC.md` — the grading criteria.
- `index.html` — the styled project page (same content as this file,
  for browser reading).
