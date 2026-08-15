# Chapter 2 Practice Bank: System Design for LLM-Powered Features

Eight short, independent scenarios, each its own fictional system — none
of them Thornwell Brokerage/PortfolioPilot or Driftwood Grocers/SubSwap
again. Each scenario is a few sentences and one design judgment. The
point isn't depth on one system (that's what the exercises did) — it's
speed and accuracy across many different systems, the way a real design
review actually feels.

## How to run

```bash
python3 starter.py
```

Fill in each `# TODO`, re-run, and watch your score climb.

## The eight scenarios

1. **Ashford Parcel** — request-path classification for an instant,
   internal ETA lookup.
2. **Bellwood Health Clinic** — deterministic vs. nondeterministic for
   confirming an appointment slot.
3. **Cranmoor Legal Aid** — architecture decision for a citation-required
   Q&A tool over a large, changing handbook.
4. **Windmere Retail** — architecture decision for a stable-format,
   high-volume brand-voice rewriter.
5. **Oakstead Credit Union (judgment)** — is "stream everything by
   default" sound reasoning, given this chapter's own trade-offs?
6. **Pinehaven Telecom (judgment)** — prioritize between an unguarded
   agentic feature and a missing golden set.
7. **Rosewick Manufacturing (production-gear)** — pick the one
   investment that actually closes a Reliability gap.
8. **Talbridge University (production-gear)** — recognize an
   over-scoped, unguarded agentic design.

## Checking your work

`score()` in both `starter.py` and `solution.py` grades your answers
automatically. `solution.py` scores a perfect 8/8.
