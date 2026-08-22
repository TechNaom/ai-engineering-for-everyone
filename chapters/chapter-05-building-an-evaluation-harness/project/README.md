# Chapter 5 Project: Build the ReturnScout Golden-Set Evaluation Harness

This project is the chapter-scoped checkpoint that starts Module 3's
project arc (the curriculum map's L2 Assisted project — build and run
an evaluation harness against a provided pipeline — ships as a
partial-scaffold project after Chapter 7, once Chapters 6 and 7 have
added a calibrated LLM-as-judge and a CI regression gate on top of the
harness this chapter builds). This project doesn't build that whole
system; it has you apply this chapter's own method — curate a golden
set, classify scoring methods, separate a smoke test from a real eval,
make a versioning call, design a swappable model interface, and sketch
persisted run history — end to end, on one concrete system you haven't
seen before, the same relationship Chapter 4's project had to the
Module 2 exam.

## The scenario

Cobalt Ridge Outdoor Gear is a fictional online outdoor-equipment
retailer. Its internal tool "ReturnScout" reads a customer's return
request and outputs a return_reason, a refund_eligibility decision, and
a customer-facing explanation. It processed 4,200 return requests last
quarter, and three real production failures have already surfaced from
customer complaints. Nobody has ever built a real golden-set evaluation
harness for it. Engineering pulled a sample of ten candidate cases from
real, anonymized traffic to seed a proposed golden set — your starting
material.

## The task

Using `starter.py`, produce:

1. **Golden-set curation** — decide include/exclude for each of ten
   candidate cases, with a real reason.
2. **Scoring-method classification** — classify four checks as
   deterministic or non-deterministic.
3. **Smoke-test design** — choose a small, fast smoke-test subset from
   your included cases that covers every known failure mode.
4. **A golden-set versioning decision** — decide whether a proposed
   new category requires a new golden-set version, with real versioning
   metadata.
5. **A swappable model interface design** — decide which of five
   harness components change with the model under test versus stay
   fixed.
6. **A run-history persistence sketch** — one example record in this
   chapter's append-only, versioned, timestamped format.

## Why this project, not something more open-ended

Chapter 4's project had you apply that chapter's contract-design method
to one concrete schema change on a system you hadn't seen before,
scoped small enough to self-check in one sitting rather than open-ended
enough to require a rubric-only human grade. This project is the
Chapter 5-specific version of that same shape: not "build a production
CI pipeline" (that's Chapters 6 and 7, and eventually the Module 3 L2
project itself), but "apply this chapter's golden-set, scoring,
smoke/eval, interface, and persistence disciplines, correctly, to a
system the lesson never showed you the answer for." Getting this right
is the prerequisite for Chapter 6's judge calibration and Chapter 7's
regression gate — both assume a working harness already exists to build
on top of, exactly as this chapter's own lesson says.

## How to run it

```bash
python3 starter.py
```

Most of this task is open-ended for the reasoning fields (there's more
than one defensible way to phrase a reason), so the script runs a
**structural self-check**: are all ten candidate cases decided with a
real reason, does the resulting golden set correctly include all three
known-failure cases and exclude both redundant ones (a fact about
ReturnScout's real traffic sample, not an opinion), are all four
scoring checks classified, is the smoke-test set a valid subset
covering every known failure mode, is the versioning decision made with
real metadata, are all five harness components classified, and is the
run-history record valid. It does not grade whether your specific prose
matches the reference solution's wording.

## How to check your work for real

1. Run the structural self-check above until it passes.
2. Compare your full response against `solution.py` — not to match its
   exact wording, but to check whether your reasoning is comparably
   concrete, whether you correctly separated coverage cases from known
   failures and from redundant duplicates, and whether your findings
   name the actual mechanism, not a generic restatement.
3. Self-grade against `RUBRIC.md`.

## Files

- `starter.py` — the scenario, your response template, and the
  structural self-check.
- `solution.py` — one complete, valid reference response.
- `RUBRIC.md` — the grading criteria.
- `index.html` — the styled project page (same content as this file,
  for browser reading).
