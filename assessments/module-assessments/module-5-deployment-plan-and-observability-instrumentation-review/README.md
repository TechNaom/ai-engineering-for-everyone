# Module 5 Combined Assessment: Deployment-Plan + Observability-Instrumentation Review

Per `docs/curriculum/CURRICULUM_MAP.md`, Module 5's stated assessment is
a "deployment-plan + observability-instrumentation review," spanning
Chapter 11 (deployment patterns) and Chapter 12 (observability). This is
that review, built during Chapter 12's own session — see
`quality-audits/chapter-12-audit.md`'s "Module 5 combined-assessment
decision" section for the full reasoning on why this was built now
rather than deferred, and why it's scoped smaller than a full chapter
project.

## The scenario

Faircross Multi-Region Retail Holdings is a fictional multi-region
retail operator. Its tool "OpsBrief" drafts daily operational status
updates for store managers across many regions, and has two real,
independent problems — one per module this assessment covers:

- **Deployment** (Chapter 11): a new prompt template is live in canary
  at a full 300-request sample, with 9 errors and a 610ms p95 latency
  against a 1% baseline error rate and 500ms baseline p95 — and its
  phrasing template lives in the same config file as store-routing state
  that was never kept in version history.
- **Observability** (Chapter 12): OpsBrief's recent daily error-rate
  window is climbing (1.2% to 2.9% over four consecutive days), still
  under the 5% hard ceiling.

## The task

Using `starter.py`, produce:

1. **Canary decision** (Chapter 11) — apply `canary_decision()` to
   OpsBrief's real canary numbers.
2. **Rollback-restorability check** (Chapter 11) — apply
   `rollback_restorability()` to OpsBrief's real config fixture.
3. **Predictive-alert decision** (Chapter 12) — apply
   `predictive_alert_decision()` to OpsBrief's real error-rate window.
4. **Cross-module review prioritization** — the one genuinely new task
   this combined assessment adds beyond either chapter's own project:
   use `rank_review_priority()` against real monthly-incident and
   customer-impact-severity fixture data for both problems to compute
   which one Faircross's engineering team should review first this
   week, then justify the computed answer against the actual numbers —
   not an assumed "deployment issues always come first" or
   "observability issues always come first" rule.

## Why this exercise, and why this scope

This deliberately reuses the exact decision functions Chapters 11 and 12
each built and tested in their own lessons and projects, applied
together to one system, rather than inventing new mechanics — the point
is synthesis across the two disciplines, not new content. It is
intentionally smaller than a full chapter project: one scenario instead
of eleven-plus fictional orgs, four parts instead of a full exercises +
practice + project buildout. See the audit's assessment-decision section
for why this scope was chosen over either a full second project or
deferring the assessment entirely.

## How to run it

```bash
python3 starter.py
```

Part 4's justification is open-ended (there's more than one defensible
way to phrase it), so the script runs a **structural self-check**: are
all three per-chapter decisions correctly computed, is the review-
priority order correctly computed from the real fixture data, and is the
justification a real, descriptive note rather than a placeholder. It
does not grade whether your justification prose matches the reference
solution's exact wording.

## How to check your work for real

1. Run the structural self-check above until it passes.
2. Compare your full response against `solution.py` — check whether your
   Part 4 justification actually references the real computed scores
   (`monthly_incidents * severity` for each problem), not a generic
   assumption about which module matters most.
3. Self-grade against `RUBRIC.md`.

## Files

- `starter.py` — the scenario, your response template, and the structural
  self-check.
- `solution.py` — one complete, valid reference response.
- `RUBRIC.md` — the grading criteria.
