# Chapter 9 Practice Bank: Latency Engineering: Streaming, Batching, and Parallelism

Eight short, independent scenarios, each its own fictional system — none of
them Verdigris Health Systems/TriagePath (the lesson) or Ondermoor Freight
Exchange/LoadCast (the exercises) again. Each scenario is a few sentences
and one judgment call about this chapter's latency-engineering discipline.
The point isn't depth on one system (that's what the exercises did) — it's
speed and accuracy across many different systems, the way triaging a real
latency complaint actually feels.

## How to run

```bash
python3 starter.py
```

Fill in each `# TODO`, re-run, and watch your score climb.

## The eight scenarios

1. **Nightjar Community Radio** — TTFT-vs-TTLT classification: a feature
   that already streams and still gets a "takes forever" complaint.
2. **Quillstone Architecture Studio (judgment)** — would streaming actually
   fix a "hangs before anything shows" complaint here?
3. **Basilwood Drone Surveys** — parallelism-safety classification: a step
   that needs a prior step's real output.
4. **Larchmoor Craft Brewery** — parallelism-safety classification: two
   genuinely independent checks.
5. **Vulpine Wildlife Sanctuary (judgment)** — is routing a live, on-site,
   waited-on question through an asynchronous batch API defensible?
6. **Innisfree Boatyard (production-gear)** — sequential-pipeline-latency
   arithmetic against three genuinely sequential steps.
7. **Halloway Waterworks Cooperative (production-gear)** — parallel-vs-
   serial arithmetic against two genuinely independent steps.
8. **Tanglewild Dry Cleaners (production-gear)** — put four steps of this
   chapter's latency-engineering method back into the correct order.

## Checking your work

`score()` in both `starter.py` and `solution.py` grades your answers
automatically. `solution.py` scores a perfect 8/8.
