# Chapter 4 Practice Bank: Structured Output and Tool-Calling Contracts

Eight short, independent scenarios, each its own fictional system —
none of them Gladstone Benefits/BenefitsBot (the lesson) or Thornbury
Travel/TripCraft (the exercises) again. Each scenario is a few sentences
and one judgment call about this chapter's discipline. The point isn't
depth on one system (that's what the exercises did) — it's speed and
accuracy across many different systems, the way a real contract review
actually feels.

## How to run

```bash
python3 starter.py
```

Fill in each `# TODO`, re-run, and watch your score climb.

## The eight scenarios

1. **Cattleman's Ridge Veterinary Supply** — strict mode: is a schema
   with `additionalProperties` left unset still strict-mode compliant?
2. **Ashgrove Property Management** — validate before use: is skipping
   an existence check on a schema-valid ID a real gap?
3. **Pinnacle Fitness Studios** — malformed-response classification: a
   schema-valid but semantically nonsensical session time.
4. **Redshaw Auto Parts** — contract versioning: does widening an enum,
   updated across both consumers, still need a new version?
5. **Colby Creek Software (judgment)** — is "we're always strict-mode
   valid" sufficient reasoning to skip further validation?
6. **Fenwick Legal Services (judgment)** — is skipping a bounded
   retry-and-fallback path because failures are rare a sound decision?
7. **Openfield Agriculture Co-op (production-gear)** — retry-budget
   arithmetic against an 8-second latency budget.
8. **Twin Rivers Grain Cooperative (production-gear)** — strict-mode
   required-field counting across 7 schema properties.

## Checking your work

`score()` in both `starter.py` and `solution.py` grades your answers
automatically. `solution.py` scores a perfect 8/8.
