# Chapter 5 Exercises: Building an Evaluation Harness

These exercises use a second scenario, deliberately different from the
lesson's Sable Ridge Insurance/ClaimScribe hook: **Copperfield Municipal
Transit**, a fictional city transit agency. Its "RiderLine" tool
classifies rider complaint tickets by category (missed_stop,
overcrowding, safety_incident, fare_dispute) and urgency (low, medium,
high) for dispatch routing. Applying the chapter's discipline to a
fresh system, from scratch, is the point. Recalling the lesson's
Sable Ridge answers by heart won't get you through these.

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

1. **Golden-set coverage audit** — classify four proposed additions to
   RiderLine's golden set as a real coverage gain or a redundant case.
2. **Scoring-method classification** — classify four checks as
   deterministic or non-deterministic per this chapter's scoring rule.
3. **Smoke test vs. real eval classification** — classify four
   scenarios into the chapter's two categories.
4. **(Production-gear) Golden-set coverage arithmetic** — compute the
   minimum number of cases needed for full combinatorial coverage of
   RiderLine's category/urgency matrix.
5. **(Production-gear) Golden-set versioning decision** — decide which
   of four proposed actions require a new, named golden-set version.
6. **(Production-gear) Runner-interface judgment** — decide which
   harness components must change with the model under test versus stay
   fixed as shared infrastructure.
7. **(Production-gear) Method ordering** — put four steps of Chapter 5's
   eval-harness build method back into the chapter's correct order.
8. **(Production-gear) Harness completeness check** — confirm every
   required component was built before a RiderLine harness counts as a
   real harness, not just a spot check.

## Checking your work

`score_exercise_*()` functions built into both `starter.py` and
`solution.py` grade your work automatically. Run either file directly to
see a score report. `solution.py` is the fully filled-in reference and
scores a perfect total (28/28) when run.
