# Chapter 1 Project (L1 Guided): Diagnose BillBuddy's Stack Gaps

This is the course's first project — the **L1 Guided** project (per the
curriculum map's project ladder), shipping in full with Chapter 1
itself rather than deferred to a later chapter, since Chapter 1's
six-layer framework is everything this project needs.

## The task

Alderwood Utilities' fictional billing assistant, BillBuddy, has been
running for two months. `starter.py` gives you six real, specific facts
about how it operates today — no attack, no exotic failure, just a
team that shipped fast and never came back to add engineering
discipline. Your job:

1. **Diagnose** — for each of the six facts, name the single stack
   layer it maps to, restate the evidence in your own words, and
   propose one concrete engineering fix.
2. **Prioritize** — order the six fixes from most to least urgent, in
   your own judgment, and justify the ordering in 2-4 sentences.

This mirrors exactly what Chapter 1's own walkthrough did for
Northfield Logistics' Wayfinder — you're now doing it yourself, on a
fresh system, without the lesson doing it for you first.

## Why this project, not something more open-ended

A first project that asked "go build an LLM feature with good
engineering practice" before you've practiced *diagnosing* gaps in an
existing one would skip the more foundational skill. Diagnosis — can
you look at a real system and correctly name what's missing, using the
six-layer vocabulary — is the skill every later chapter's hands-on work
depends on. Building new systems with the missing layers already
filled in is what Chapters 3-12's own exercises and projects have you
practice, one layer at a time.

## How to run it

```bash
python3 starter.py
```

This project is intentionally open-ended (there's more than one
defensible fix for most of these gaps), so the script runs a
**structural self-check**: are all six facts diagnosed, does each map
to a genuinely different layer, is every field real (not a placeholder
one-word answer), and does your prioritized order use all six layers
exactly once. It does not grade whether your specific wording matches
a reference answer.

## How to check your work for real

1. Run the structural self-check above until it passes.
2. Compare your full diagnosis against `solution.py` — not to match
   its exact wording, but to check whether your reasoning is
   comparably concrete and whether your fixes are genuinely
   engineering changes, not "be more careful."
3. Self-grade against `RUBRIC.md`.

## Files

- `starter.py` — the scenario, your diagnosis template, and the
  self-check.
- `solution.py` — one complete, valid reference diagnosis.
- `RUBRIC.md` — the grading criteria.
- `index.html` — the styled project page (same content as this file,
  for browser reading).
