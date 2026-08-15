# Chapter 2 Exercises: System Design for LLM-Powered Features

These exercises use a second scenario, deliberately different from the
lesson's Thornwell Brokerage/PortfolioPilot hook: **Driftwood Grocers**,
a fictional online grocery delivery company. Its "SubSwap" assistant is
supposed to text a customer a proposed substitute when an item is out of
stock at pack time, drawn from a live inventory system, and wait for a
reply (or auto-approve under a configured price-difference threshold)
before the order gets packed. Nobody has designed SubSwap's architecture
yet — applying Chapter 2's method to a fresh feature, from scratch, is
the point. Recalling the lesson's PortfolioPilot answers by heart won't
get you through these.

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

1. **Request path classification** — classify three SubSwap scenarios as
   synchronous, asynchronous, or streaming.
2. **Deterministic vs. nondeterministic** — decide which of five SubSwap
   subtasks belong in deterministic code versus the model's own job.
3. **(Production-gear) Architecture decision** — pick the right
   architecture (plain prompt, RAG, fine-tune, or agent) for four
   proposed Driftwood features.
4. **(Production-gear) Failure-mode matching** — match four SubSwap
   failure modes to the correct first control.
5. **(Production-gear) Concurrency arithmetic** — compute the minimum
   number of concurrent workers SubSwap needs at peak evening volume
   under a synchronous, blocking request path.
6. **(Production-gear) Stack-layer mapping** — map five SubSwap design
   gaps to the single stack layer each one is missing.
7. **(Production-gear) Method ordering** — put four steps of Chapter 2's
   design-review method back into the chapter's correct order.
8. **(Production-gear) Full-stack completeness check** — confirm all six
   stack layers were at least considered while designing SubSwap.

## Checking your work

`score_exercise_*()` functions built into both `starter.py` and
`solution.py` grade your work automatically. Run either file directly to
see a score report. `solution.py` is the fully filled-in reference and
scores a perfect total when run.
