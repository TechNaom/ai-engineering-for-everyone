# Chapter 6 Project: Calibrate a Judge and Design Human-in-the-Loop Review for SupportScribe

This project is the chapter-scoped checkpoint that continues Module 3's
project arc, the same relationship Chapter 5's ReturnScout project had
to the Module 3 L2 project (which ships after Chapter 7, once this
chapter's judge/human-loop discipline and Chapter 7's CI gate both
exist to build on). This project doesn't build a full production
pipeline; it has you apply this chapter's own method — design an
anchored rubric, choose a judge model, calibrate it against real human
labels, identify bias failure modes from real incident data, and design
a human-in-the-loop sampling and escalation policy — end to end, on one
concrete system you haven't seen before.

## The scenario

Thornhollow Delivery Co-op is a fictional last-mile delivery company.
Its internal tool "SupportScribe" reads a support agent's refund-dispute
decision and drafts a customer-facing explanation — a `decision_code`
(approved/denied/partial, deterministic), a `refund_amount`
(deterministic), and a free-text explanation paragraph with no single
correct wording. SupportScribe processes 5,000 disputes a week. A first
attempt at an LLM-as-judge for the explanation field has been built but
never calibrated, and no human-in-the-loop policy exists yet. Four real
incidents involving the judge's behavior have already been logged.

## The task

Using `starter.py`, produce:

1. **Judge rubric design** — write a real, anchored 5-level rubric for
   the explanation-quality field.
2. **Judge-model choice** — pick the right judge model from three
   candidates and justify it.
3. **Judge calibration** — compute an agreement rate from real
   judge/human score pairs and decide whether the judge clears the
   trust bar for unsupervised production use.
4. **Bias identification** — classify four of SupportScribe's own real
   incidents by bias type (self-preference, position, verbosity, drift).
5. **Human-in-the-loop design** — compute the total weekly human-review
   volume from a priority-plus-baseline sampling policy, and classify
   which case attributes should trigger mandatory escalation.

## Why this project, not something more open-ended

Chapter 5's project had you apply that chapter's golden-set method to a
system you hadn't seen before, scoped small enough to self-check in one
sitting. This project is the Chapter 6-specific version of that same
shape: not "build a production judge-scoring pipeline" (that's an
eventual Module 3 capstone, after Chapter 7's CI gate exists too), but
"apply this chapter's rubric-design, judge-choice, calibration,
bias-identification, and human-review-design disciplines, correctly, to
a system the lesson never showed you the answer for."

## How to run it

```bash
python3 starter.py
```

Parts 1 and 2 are open-ended for their reasoning fields (there's more
than one defensible way to phrase a rubric level or a judge-choice
justification), so the script runs a **structural self-check**: are all
5 rubric levels present with real descriptions, is the judge model
choice distinct from the generator with real reasoning, is the
calibration arithmetic correct, does the production-readiness decision
correctly compare the rate to the trust bar, are all 4 bias incidents
correctly identified (an objective fact about the incident descriptions,
not an opinion), is the weekly sampling arithmetic correct, and are all
5 escalation triggers correctly classified (also objective, given the
scenario's stated stakes). It does not grade whether your rubric's or
justification's specific prose matches the reference solution's wording.

## How to check your work for real

1. Run the structural self-check above until it passes.
2. Compare your full response against `solution.py` — not to match its
   exact wording, but to check whether your rubric levels are as
   concrete, your judge-choice reasoning names the actual self-preference
   mechanism, and your calibration finding correctly connects the
   below-trust-bar result to what it implies for human-review volume.
3. Self-grade against `RUBRIC.md`.

## Files

- `starter.py` — the scenario, your response template, and the
  structural self-check.
- `solution.py` — one complete, valid reference response.
- `RUBRIC.md` — the grading criteria.
- `index.html` — the styled project page (same content as this file,
  for browser reading).
