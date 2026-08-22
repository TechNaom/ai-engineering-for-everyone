# Chapter 10 Exercises: Reliability Engineering: Retries, Fallbacks, and Circuit Breakers

These exercises use a second scenario, deliberately different from the
lesson's Pikeman Freight Underwriters/BindLine hook: **Loxley Community
Bank**, a fictional retail bank. Its teller-facing tool "LedgerAssist"
drafts account-balance inquiry responses and dispute-resolution summaries
while a customer stands at the counter. Engineering is retrofitting
LedgerAssist with real retry, fallback, and circuit-breaker logic.
Applying the chapter's reliability-engineering discipline to a fresh
system, from scratch, is the point. Recalling the lesson's BindLine
answers by heart won't get you through these.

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

1. **Retryable-vs-not classification** — decide whether four LedgerAssist
   failure symptoms are retryable (transient) or not (deterministic).
2. **Fallback-choice judgment** — decide the correct fallback
   (secondary model, cached response, or clear failure) for four
   scenarios.
3. **Circuit-breaker-trip judgment** — decide whether a breaker should
   trip for four scenarios.
4. **(Production-gear) Exponential backoff arithmetic** — use
   `exponential_backoff_delay()` to compute a real retry delay.
5. **(Production-gear) Retryable classification via function** — use
   `is_retryable()` against a real error kind.
6. **(Production-gear) Circuit-breaker threshold arithmetic** — use
   `circuit_should_trip()` against a real failure count.
7. **(Production-gear) Fallback decision via function** — use
   `decide_fallback()` against LedgerAssist's real balance-inquiry
   fixture.
8. **(Production-gear) Method ordering** — put four steps of this
   chapter's reliability-engineering method back into the correct order.

## Checking your work

`score_exercise_*()` functions built into both `starter.py` and
`solution.py` grade your work automatically. Run either file directly to
see a score report. `solution.py` is the fully filled-in reference and
scores a perfect total when run.
