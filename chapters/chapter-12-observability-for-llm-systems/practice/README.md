# Chapter 12 Practice Bank: Observability for LLM Systems

Eight short, independent scenarios, each its own fictional system — none of
them Thorncastle Digital Commerce/TicketFlow (the lesson) or Galewood
Freight Solutions/DispatchNote (the exercises) again. Each scenario is a
few sentences and one judgment call about this chapter's observability
discipline. The point isn't depth on one system (that's what the
exercises did) — it's speed and accuracy across many different systems,
the way triaging a real observability gap actually feels.

## How to run

```bash
python3 starter.py
```

Fill in each `# TODO`, re-run, and watch your score climb.

## The eight scenarios

1. **Foxhaven Municipal Court System** — log-completeness classification: a
   log entry missing its request ID.
2. **Wrensdale Retail Analytics (judgment)** — trace-validity classification:
   two supposedly-sequential sibling spans that overlap.
3. **Calderleigh Home Insurance** — predictive-vs-reactive classification:
   a monitor that only fires after a fixed threshold is already crossed.
4. **Marlowfield Manufacturing (judgment)** — is an aggregate error rate
   alone sufficient to catch a technically-valid-but-degraded output?
5. **Sorrelfield Grain Traders (judgment)** — is skipping span-based
   tracing ever defensible for a genuinely single-step, non-pipeline call?
6. **Nettlebrook Community Bank (production-gear)** — log-completeness
   arithmetic against a real entry missing two fields.
7. **Amberglass Optical Retailers (production-gear)** — trace-ordering
   arithmetic against a real trace with a child span outliving its parent.
8. **Hollowmere Legal Partners (production-gear)** — put four steps of
   this chapter's observability method back into the correct order.

## Checking your work

`score()` in both `starter.py` and `solution.py` grades your answers
automatically. `solution.py` scores a perfect 8/8.
