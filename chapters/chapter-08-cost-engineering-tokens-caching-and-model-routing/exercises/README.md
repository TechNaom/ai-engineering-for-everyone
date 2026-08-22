# Chapter 8 Exercises: Cost Engineering: Tokens, Caching, and Model Routing

These exercises use a second scenario, deliberately different from the
lesson's Kettleford Analytics/InsightLoop hook: **Vesterly Mutual
Insurance**, a fictional insurer. Its internal tool "ClaimLine" reads a
claim decision and drafts a customer-facing explanation. Applying the
chapter's cost-engineering discipline to a fresh system, from scratch, is
the point. Recalling the lesson's InsightLoop answers by heart won't get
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

1. **Token-waste identification** — classify four ClaimLine practices as
   `waste` or `not_waste`.
2. **Caching-type classification** — decide `exact_match`, `semantic`, or
   `no_cache` for four request patterns.
3. **Routing-decision classification** — decide `route_cheap`,
   `route_expensive`, or `escalate_uncertain` for four scenarios.
4. **(Production-gear) Request-cost arithmetic** — use the chapter's
   `request_cost()` against real token counts and a live-fetched rate.
5. **(Production-gear) Cache-savings arithmetic** — use `cache_savings()`
   to compute how much a cached, repeated prefix actually saves.
6. **(Production-gear) Routing-savings arithmetic** — use
   `routing_savings()` to compute the daily savings from routing most
   traffic to a cheaper model.
7. **(Production-gear) Threshold-strategy classification** — decide
   `loose` or `strict` semantic-cache thresholds for four domains.
8. **(Production-gear) Method ordering** — put four steps of this
   chapter's cost-engineering method back into the correct order.

## Checking your work

`score_exercise_*()` functions built into both `starter.py` and
`solution.py` grade your work automatically. Run either file directly to
see a score report. `solution.py` is the fully filled-in reference and
scores a perfect total when run.
