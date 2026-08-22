# Chapter 8 Practice Bank: Cost Engineering: Tokens, Caching, and Model Routing

Eight short, independent scenarios, each its own fictional system — none of
them Kettleford Analytics/InsightLoop (the lesson) or Vesterly Mutual
Insurance/ClaimLine (the exercises) again. Each scenario is a few sentences
and one judgment call about this chapter's cost-engineering discipline. The
point isn't depth on one system (that's what the exercises did) — it's
speed and accuracy across many different systems, the way triaging a real
cost report actually feels.

## How to run

```bash
python3 starter.py
```

Fill in each `# TODO`, re-run, and watch your score climb.

## The eight scenarios

1. **Juniper Hollow Landscaping** — caching-type classification: a static,
   never-changing system prompt resent on every call.
2. **Lindenmoor Realty Group** — routing-decision classification: a simple,
   high-confidence lookup.
3. **Underpass Regional Freight** — caching-type classification: a
   claim-specific, never-repeated request.
4. **Yarrowfield Veterinary Clinic** — routing-decision classification: a
   low-confidence, ambiguous request.
5. **Zenith Coastal Aquarium (judgment)** — is a loose semantic-cache
   threshold, enabled by default, a sound choice for a general visitor-FAQ
   bot?
6. **Ridgemont Public Library (production-gear)** — cache-savings
   arithmetic against a stated repeat count and rate.
7. **Grovewell Bicycle Works (production-gear)** — request-cost arithmetic
   against a stated token count and rate.
8. **Ivywell Senior Care Network (production-gear)** — put four steps of
   this chapter's cost-engineering method back into the correct order.

## Checking your work

`score()` in both `starter.py` and `solution.py` grades your answers
automatically. `solution.py` scores a perfect 8/8.
