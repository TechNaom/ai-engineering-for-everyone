# Chapter 1 Exercises: The LLM Engineering Stack

These exercises use a second scenario, deliberately different from the
lesson's Northfield Logistics/Wayfinder hook: **ClearDesk**, a fictional
internal IT-helpdesk assistant. Employees message it in a support
portal; it reads the ticket and returns a structured JSON decision for
a downstream router: which team queue to route to, a one-line summary,
and a priority score. ClearDesk calls a hosted model API (not a local
one) for every ticket, at real per-token cost. Applying the six-layer
stack to a fresh scenario is the point — recalling the lesson's answers
by heart won't get you through these.

## How to run

You'll need Python 3 installed. Check with:

```bash
python3 --version
```

Then run the starter file:

```bash
python3 starter.py
```

It prints a score report. Fill in each `# TODO`, re-run, and watch your
score climb toward the total.

## The eight tasks

1. **Map failures to stack layers** — assign the correct stack-layer ID
   to five ClearDesk failure descriptions.
2. **Layer dependency reasoning** — decide whether one layer's failure
   makes another layer's problem harder to catch.
3. **(Production-gear) Evaluate which fixes address Evaluation** — given
   four candidate fixes, decide which ones actually address the
   Evaluation layer versus which address a different layer entirely.
4. **(Production-gear) Cost engineering arithmetic** — compute real
   per-ticket and monthly cost figures using the GPT-4.1 pricing cited
   in the lesson.
5. **(Production-gear) Reliability control selection** — pick the right
   first reliability control for a recurring timeout.
6. **(Production-gear) Deployment rollout plan selection** — pick the
   rollout plan that matches this course's staged-deployment guidance.
7. **(Production-gear) Observability monitor design** — name a concrete
   monitor (metric plus threshold) that would have caught Exercise 4's
   cost math going wrong in production within the hour.
8. **(Production-gear) Full-stack completeness check** — confirm all six
   stack layers were at least considered while working through this
   chapter's exercises, the same completeness gate a real team runs
   before an LLM feature ships.

## Checking your work

`score_exercise_*()` functions built into both `starter.py` and
`solution.py` grade your work automatically. Run either file directly
to see a score report. `solution.py` is the fully filled-in reference
and scores a perfect total when run. Your own wording for the
open-ended tasks (Exercises 4's numbers must match; Exercise 7's
monitor just needs a real metric and threshold, not exact wording) is
checked for substance, not an exact string match.
