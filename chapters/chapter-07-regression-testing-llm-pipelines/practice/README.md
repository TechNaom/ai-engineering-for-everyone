# Chapter 7 Practice Bank: Regression Testing LLM Pipelines

Eight short, independent scenarios, each its own fictional system —
none of them Harrowgate Systems/ReleaseNote (the lesson) or Vaultridge
Bank/DisputeDraft (the exercises) again. Each scenario is a few
sentences and one judgment call about this chapter's regression-gate
discipline. The point isn't depth on one system (that's what the
exercises did) — it's speed and accuracy across many different systems,
the way reviewing a real gate's decision actually feels.

## How to run

```bash
python3 starter.py
```

Fill in each `# TODO`, re-run, and watch your score climb.

## The eight scenarios

1. **Pemberton School District** — threshold-type classification: should
   a free-text absence-note "reads clearly" check use zero-tolerance or
   a tolerance band?
2. **Saltmere Marina Co-op** — gate-outcome classification: a
   deterministic field regresses from baseline.
3. **Ironwood Furniture Makers** — gate-outcome classification: a judge
   field regresses from baseline at high confidence.
4. **Glasswing Publishing House** — gate-outcome classification: a judge
   field regresses from baseline at low confidence.
5. **Thackeray Wealth Advisors (judgment)** — is it sound to update the
   baseline after every run, regardless of the gate's decision?
6. **Dunmore Dairy Cooperative (production-gear)** — regression
   arithmetic against a stated tolerance.
7. **Oberlin Ferry Authority (production-gear)** — combined
   deterministic-plus-judge gate-decision arithmetic.
8. **Brindlewood Pet Hospital Group (production-gear)** — put four steps
   of this chapter's regression-gate method back into the correct order.

## Checking your work

`score()` in both `starter.py` and `solution.py` grades your answers
automatically. `solution.py` scores a perfect 8/8.
