# Module 4 Combined Assessment: Applied Cost/Latency/Reliability Engineering Exercise

Per `docs/curriculum/CURRICULUM_MAP.md`, Module 4's stated assessment is
an "applied cost/latency/reliability engineering exercise," spanning
Chapter 8 (cost), Chapter 9 (latency), and Chapter 10 (reliability). This
is that exercise, built during Chapter 10's own session — see
`quality-audits/chapter-10-audit.md`'s "Module 4 combined-assessment
decision" section for the full reasoning on why this was built now
rather than deferred, and why it's scoped smaller than a full chapter
project.

## The scenario

Pellham Shipping is a fictional parcel-shipping company. Its
customer-facing chat tool "RouteBrief" answers live questions about a
customer's shipment status, and has three real, independent problems —
one per axis this module covers:

- **Cost** (Chapter 8): the same "where's my package" question, reworded
  slightly, gets sent to the model fresh every time, even when the
  underlying tracking data hasn't changed in the last several minutes.
- **Latency** (Chapter 9): RouteBrief runs a 3-step pipeline (look up
  tracking data, reason about any delay, draft a customer-friendly
  reply) and shows nothing on screen until all three steps and the full
  reply are done.
- **Reliability** (Chapter 10): the carrier-status lookup this pipeline
  depends on occasionally times out or errors, and RouteBrief has no
  retry, fallback, or circuit-breaker logic at all.

## The task

Using `starter.py`, produce:

1. **Cost decision** (Chapter 8) — apply `should_use_cache()` to a real
   repeated-question scenario.
2. **Latency decision** (Chapter 9) — apply `decide_streaming()` to
   RouteBrief's real pipeline features.
3. **Reliability decisions** (Chapter 10) — apply `decide_fallback()`
   and `circuit_should_trip()` to RouteBrief's carrier-status dependency.
4. **Cross-axis prioritization** — the one genuinely new task this
   combined assessment adds beyond any single chapter's own project: use
   `rank_fix_priority()` against real monthly-incident and
   customer-impact-severity fixture data for all three problems to
   compute which one Pellham's engineering team should fix first this
   sprint, then justify the computed answer against the actual numbers —
   not an assumed "reliability always comes first" rule.

## Why this exercise, and why this scope

This deliberately reuses the exact decision functions Chapters 8, 9, and
10 each built and tested in their own lessons and projects, applied
together to one system, rather than inventing new mechanics — the point
is synthesis across the three disciplines, not new content. It is
intentionally smaller than a full chapter project: one scenario instead
of eleven fictional orgs, four parts instead of a full exercises +
practice + project buildout. See the audit's assessment-decision section
for why this scope was chosen over either a full second project or
deferring the assessment entirely.

## How to run it

```bash
python3 starter.py
```

Part 4's justification is open-ended (there's more than one defensible
way to phrase it), so the script runs a **structural self-check**: are
all three per-chapter decisions correctly computed, is the priority
order correctly computed from the real fixture data, and is the
justification a real, descriptive note rather than a placeholder. It
does not grade whether your justification prose matches the reference
solution's exact wording.

## How to check your work for real

1. Run the structural self-check above until it passes.
2. Compare your full response against `solution.py` — check whether your
   Part 4 justification actually references the real computed scores
   (`monthly_incidents * severity` for each problem), not a generic
   assumption about which axis matters most.
3. Self-grade against `RUBRIC.md`.

## Files

- `starter.py` — the scenario, your response template, and the structural
  self-check.
- `solution.py` — one complete, valid reference response.
- `RUBRIC.md` — the grading criteria.
