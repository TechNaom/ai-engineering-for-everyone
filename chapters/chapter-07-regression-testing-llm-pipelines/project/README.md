# Chapter 7 Project: Design a Regression Gate for DispatchBrief

This project is the chapter-scoped checkpoint completing Module 3's
project arc: Chapter 5's ReturnScout project applied the harness method,
Chapter 6's SupportScribe project applied the judge-calibration and
human-review method, and this project applies this chapter's own
regression-gate design method — per-field thresholds, baseline
comparison, confidence-aware gate decisions, and baseline-update
hygiene — end to end, on one concrete system you haven't seen before.

## The scenario

Marlstone Logistics Network is a fictional trucking and freight
dispatch company. Its internal tool "DispatchBrief" reads a completed
delivery leg and drafts a handoff note for the next shift: a
`load_status` field (on_time/delayed/at_risk, deterministic), an
`eta_variance` field (a numeric minutes value, deterministic), and a
free-text handoff note with no single correct wording (judge-scored,
already calibrated per Chapter 6's discipline, with a human-review
policy already in place). The team has a working Chapter 5 harness and
a working Chapter 6 judge — what they don't have yet is a regression
gate wired into their merge process. Four real incidents from
DispatchBrief's history are already logged.

## The task

Using `starter.py`, produce:

1. **Per-field threshold design** — choose a threshold type
   (zero-tolerance or tolerance-band) for each of DispatchBrief's three
   fields, with real reasoning naming what makes each field the kind of
   field it is.
2. **Regression computation** — use the chapter's `compute_regression()`
   against a real baseline-versus-candidate score comparison, and write
   a finding explaining what it shows.
3. **Gate decision** — use the chapter's `gate_decision()`, factoring in
   the judge's own reported confidence, to determine the correct
   BLOCK / NEEDS_HUMAN_REVIEW / PASS outcome.
4. **Baseline-update decision** — given the gate's outcome and a human
   reviewer's verdict, decide whether the stored baseline should update.
5. **Incident classification** — classify four of DispatchBrief's real
   incidents as correctly passed, correctly blocked, correctly
   escalated, or a floor-only miss (this chapter's central failure
   shape, from the lesson's own Harrowgate hook).

## Why this project, not something more open-ended

Chapters 5 and 6's projects each applied that chapter's own method to a
fresh system, scoped small enough to self-check in one sitting. This
project is the Chapter 7-specific version of that same shape: not
"build a production CI pipeline" (that's the kind of system a real
engineering team assembles with real tooling), but "apply this
chapter's threshold-design, regression-computation, gate-decision, and
baseline-hygiene disciplines, correctly, to a system the lesson never
showed you the answer for."

## How to run it

```bash
python3 starter.py
```

Part 1's reasoning fields are open-ended (there's more than one
defensible way to phrase the reasoning), so the script runs a
**structural self-check**: are all 3 threshold types present with real
reasoning, are they the objectively correct type for each field, is the
regression computation correct, is the finding a real note and not a
placeholder, is the gate decision correctly computed, does the
baseline-update decision correctly follow the gate result and human
verdict, and are all 4 incidents correctly classified (an objective
fact about each incident's description, not an opinion). It does not
grade whether your reasoning prose matches the reference solution's
exact wording.

## How to check your work for real

1. Run the structural self-check above until it passes.
2. Compare your full response against `solution.py` — not to match its
   exact wording, but to check whether your threshold reasoning names
   the actual mechanism (ambiguity versus noise), and whether your
   regression finding correctly connects the delta to the threshold it
   crossed.
3. Self-grade against `RUBRIC.md`.

## Files

- `starter.py` — the scenario, your response template, and the
  structural self-check.
- `solution.py` — one complete, valid reference response.
- `RUBRIC.md` — the grading criteria.
- `index.html` — the styled project page (same content as this file,
  for browser reading).
