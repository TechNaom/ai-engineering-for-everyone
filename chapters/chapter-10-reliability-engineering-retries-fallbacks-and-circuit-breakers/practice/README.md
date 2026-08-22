# Chapter 10 Practice Bank: Reliability Engineering: Retries, Fallbacks, and Circuit Breakers

Eight short, independent scenarios, each its own fictional system — none of
them Pikeman Freight Underwriters/BindLine (the lesson) or Loxley
Community Bank/LedgerAssist (the exercises) again. Each scenario is a few
sentences and one judgment call about this chapter's reliability-
engineering discipline. The point isn't depth on one system (that's what
the exercises did) — it's speed and accuracy across many different
systems, the way triaging a real reliability incident actually feels.

## How to run

```bash
python3 starter.py
```

Fill in each `# TODO`, re-run, and watch your score climb.

## The eight scenarios

1. **Wetherby Textile Mills** — retryable-vs-not classification: an HTTP
   429 rate-limit response.
2. **Farleigh Orchards (judgment)** — should a working secondary model or
   a stale cache win as the fallback?
3. **Duncliffe Media Group** — circuit-breaker-trip classification: 5
   consecutive failures at a threshold of 5.
4. **Crowmarsh Analytics** — circuit-breaker-trip classification: 2
   failures with resets in between, threshold of 8.
5. **Stonecrop Veterinary Labs (judgment)** — does exponential backoff
   make retrying a deterministic 400 error safe?
6. **Halcombe Ferry Lines (production-gear)** — exponential-backoff-delay
   arithmetic for a 4th retry attempt.
7. **Wickmoor Underwriters (production-gear)** — circuit-breaker
   threshold arithmetic at exactly the trip point.
8. **Barrowfield Machine Works (production-gear)** — put four steps of
   this chapter's reliability-engineering method back into the correct
   order.

## Checking your work

`score()` in both `starter.py` and `solution.py` grades your answers
automatically. `solution.py` scores a perfect 8/8.
