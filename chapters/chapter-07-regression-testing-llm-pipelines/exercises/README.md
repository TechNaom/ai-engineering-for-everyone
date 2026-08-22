# Chapter 7 Exercises: Regression Testing LLM Pipelines

These exercises use a second scenario, deliberately different from the
lesson's Harrowgate Systems/ReleaseNote hook: **Vaultridge Bank**, a
fictional retail bank. Its internal tool "DisputeDraft" reads a card-
dispute decision and drafts a customer-facing explanation. Applying the
chapter's regression-gate discipline to a fresh system, from scratch, is
the point. Recalling the lesson's ReleaseNote answers by heart won't get
you through these.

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

1. **Threshold-type classification** — classify four checks as
   zero-tolerance (deterministic) or tolerance-band (judge-scored).
2. **Gate-outcome classification** — decide BLOCK, NEEDS_HUMAN_REVIEW,
   or PASS for four regression scenarios.
3. **Threshold-design audit** — classify four gate designs as good
   (per-field thresholds) or bad (one global threshold).
4. **(Production-gear) Regression computation arithmetic** — use the
   chapter's `compute_regression()` to determine whether a field
   regressed.
5. **(Production-gear) Gate decision arithmetic** — use the chapter's
   `gate_decision()` to determine the correct outcome.
6. **(Production-gear) Baseline update decision** — decide whether the
   baseline should update after four different gate outcomes.
7. **(Production-gear) Field-threshold-type assignment** — classify
   five DisputeDraft fields by threshold type.
8. **(Production-gear) Method ordering** — put four steps of this
   chapter's regression-gate method back into the correct order.

## Checking your work

`score_exercise_*()` functions built into both `starter.py` and
`solution.py` grade your work automatically. Run either file directly to
see a score report. `solution.py` is the fully filled-in reference and
scores a perfect total (24/24) when run.
