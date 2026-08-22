# Chapter 13 Project: Emberlyn Regional Transit Authority's Production LLM System Design

This is the course's Level 4 "Architecture Challenge" — the final project
of the course, and a genuinely different shape from every project before
it. Chapters 5 through 12 each gave you a starter script with real
fixture data and TODOs to fill in. This one gives you a business problem
only, no scaffold, no provided pipeline — the same shape a real
architecture-review request actually arrives in.

## The business problem

Emberlyn Regional Transit Authority is a fictional public transit
authority. Two of its teams each want an LLM-powered feature:

- **CommuteNote** — a rider-facing chat assistant embedded in Emberlyn's
  transit app. A rider asks a real-time question ("how do I get from
  Foxglove Ave to the North Terminal right now, and is anything
  disrupting my usual route") and gets a live, current answer, pulling
  from Emberlyn's real vehicle-location and service-disruption feeds.
  This is used by tens of thousands of riders across the region every
  day.
- **MaintainNote** — an internal tool for Emberlyn's fleet-maintenance
  engineers. After a vehicle inspection or repair, an engineer's raw
  field notes get turned into a structured, compliance-ready
  maintenance-report entry, which the engineer reviews before it's filed
  into Emberlyn's regulatory maintenance record. Used by a small
  maintenance team, a modest number of times per week.

Both components will be built and operated by the same small Emberlyn
platform team.

## What you produce

A complete design document, using `DESIGN_DOCUMENT_TEMPLATE.md` as your
starting structure, covering **both** components:

1. For each component: a real architecture decision (Chapter 2's
   Design-Review Method, in full — job-to-be-done, request path,
   deterministic/nondeterministic split, architecture decision).
2. For each component: a real system profile (the five facts this
   chapter's composition method uses) and the composition depths that
   profile implies for Chapters 5, 8, 9, 10, 11, and 12.
3. For each component, at the depth your own profile assigned: a real
   evaluation plan, cost-engineering plan, latency-engineering plan,
   reliability-engineering plan, deployment plan, and observability
   plan — naming specific mechanisms from the relevant chapter, not
   generic "best practices."
4. A cross-component synthesis: why the two components' depths diverge
   (or don't), what would change each profile in the future, and one
   real shared-infrastructure risk from having both built by the same
   small team.

## Why this artifact shape, not a `starter.py`

Read `../quality-audits/chapter-13-audit.md`'s "L4 artifact-shape
decision" section for the full reasoning. Short version: a business
problem with no provided pipeline and no scaffold has no fixture data for
a Python script to grade against — the actual deliverable is closer to a
real architecture-decision-record-style document than a filled-in
exercise file. This project still includes real, objectively-checkable
arithmetic (the profile-to-depths computation, checked mechanically by
`self_check.py`), but the rest — the reasoning behind each decision — is
graded qualitatively, against `RUBRIC.md`, the same way a real
architecture review would be.

## How to do this project

1. Copy `DESIGN_DOCUMENT_TEMPLATE.md` to your own file (e.g.
   `my_design_document.md`) and fill in every section for both
   components. Keep the `python` code blocks' structure exactly as given
   — `self_check.py` parses them directly.
2. Run the structural self-check against your own file:

   ```bash
   python3 self_check.py my_design_document.md
   ```

   This confirms every required section is present and that your
   declared `depths` actually match what your declared `profile`
   implies — it does not grade your prose.
3. Compare your document against `solution/SOLUTION_DESIGN_DOCUMENT.md` —
   not to match its exact wording, but to check whether your reasoning
   names real, specific mechanisms the way the reference does.
4. Self-grade against `RUBRIC.md`.

## Files

- `DESIGN_DOCUMENT_TEMPLATE.md` — the business problem's required
  document structure, with TODOs.
- `self_check.py` — the structural self-check (section-presence and
  profile-to-depths arithmetic only).
- `solution.py` — runs `self_check.py` against the reference document and
  confirms it passes.
- `solution/SOLUTION_DESIGN_DOCUMENT.md` — one complete, valid reference
  response.
- `RUBRIC.md` — the qualitative grading criteria.
- `index.html` — the styled project page (same content as this file, for
  browser reading).
