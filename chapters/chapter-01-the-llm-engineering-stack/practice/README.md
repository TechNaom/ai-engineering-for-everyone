# Chapter 1 Practice Bank: The LLM Engineering Stack

Eight short, independent scenarios, each its own fictional system — none
of them Northfield Logistics/Wayfinder or ClearDesk again. Each scenario
is a few sentences and one judgment question. The point isn't depth on
one system (that's what the exercises did) — it's speed and accuracy
across many different systems, the way a real engineering review
actually feels.

## How to run

```bash
python3 starter.py
```

Fill in each `# TODO`, re-run, and watch your score climb.

## The eight scenarios

1. **PulseNews** — a prompt duplicated across three services with no
   single source of truth.
2. **BrightPath Tutoring** — shipped after checking only three easy,
   hand-picked examples.
3. **Solstice Realty** — no output-length cap; cost doubled silently
   after a model update.
4. **Anchorline Insurance** — no retry or fallback during a provider
   outage.
5. **Cedarview Bank (judgment)** — is shipping to 100% of traffic at a
   quiet hour an adequate substitute for a real staged rollout?
6. **Harborline Freight (judgment)** — prioritize between two real but
   unequal gaps, only one fixable before launch.
7. **Meridian Health Records (production-gear)** — pick the one
   investment that actually builds Observability.
8. **Fernbrook Municipal Services (production-gear)** — name both stack
   layers most directly missing from a "we move fast" shipping process.

## Checking your work

`score()` in both `starter.py` and `solution.py` grades your answers
automatically. `solution.py` scores a perfect 8/8.
