# Chapter 5 Practice Bank: Building an Evaluation Harness

Eight short, independent scenarios, each its own fictional system —
none of them Sable Ridge Insurance/ClaimScribe (the lesson) or
Copperfield Municipal Transit/RiderLine (the exercises) again. Each
scenario is a few sentences and one judgment call about this chapter's
discipline. The point isn't depth on one system (that's what the
exercises did) — it's speed and accuracy across many different
systems, the way a real eval-harness review actually feels.

## How to run

```bash
python3 starter.py
```

Fill in each `# TODO`, re-run, and watch your score climb.

## The eight scenarios

1. **Fairhaven Municipal Water Utility** — golden-set coverage audit: is
   a seventh case identical in shape to six existing cases a real
   coverage gain or a redundant addition?
2. **Briarcliff Dental Group** — scoring-method classification: should a
   free-text clinical-narrative check be scored deterministically or
   with a non-deterministic judge?
3. **Kestrel Peak Ski Resort** — smoke test vs. real eval: is a 5-case,
   sub-10-second canary run on every commit a smoke test or a real
   eval?
4. **Oldfield Grain Exchange** — golden-set versioning judgment: does
   correcting an existing case's expected output (a data-entry error)
   require a new, named golden-set version?
5. **Thistledown Home Health** — swappable interface vs. fixed
   infrastructure: does the append-only history-log file format change
   with the model under test, or stay fixed?
6. **Marchbanks Legal Aid Clinic (judgment)** — is a clean smoke-test
   pass sufficient evidence to skip the full golden-set eval before a
   100% rollout?
7. **Corvid Bay Logistics (production-gear)** — golden-set coverage
   arithmetic across a 5-zone by 4-shift matrix.
8. **Elmsworth Community College (production-gear)** — put four steps of
   this chapter's six-step build method back into the correct order.

## Checking your work

`score()` in both `starter.py` and `solution.py` grades your answers
automatically. `solution.py` scores a perfect 8/8.
