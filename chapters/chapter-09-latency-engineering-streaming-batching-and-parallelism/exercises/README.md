# Chapter 9 Exercises: Latency Engineering: Streaming, Batching, and Parallelism

These exercises use a second scenario, deliberately different from the
lesson's Verdigris Health Systems/TriagePath hook: **Ondermoor Freight
Exchange**, a fictional freight-matching broker. Its dispatcher tool
"LoadCast" matches an available truck to an open load, prices the match,
and drafts a confirmation message — three steps run one after another
because each needs the previous step's real output. Applying the
chapter's latency-engineering discipline to a fresh system, from scratch,
is the point. Recalling the lesson's TriagePath answers by heart won't get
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

1. **TTFT-vs-TTLT classification** — decide whether four LoadCast symptoms
   are really a time-to-first-token problem or a time-to-last-token
   problem.
2. **Streaming-applicability classification** — decide whether streaming
   would actually address four stated complaints.
3. **Parallelism-safety classification** — decide `safe_to_parallelize` or
   `blocked_by_dependency` for four step pairs.
4. **(Production-gear) Sequential pipeline latency arithmetic** — use
   `sequential_latency()` to compute LoadCast's real end-to-end pipeline
   time.
5. **(Production-gear) Parallel-vs-serial arithmetic** — use
   `parallel_latency()` and `sequential_latency()` to compute the real
   time saved by parallelizing two independent steps.
6. **(Production-gear) Perceived-latency threshold arithmetic** — use
   `classify_perceived_latency()` against this chapter's cited
   response-time research.
7. **(Production-gear) Batching-window wait arithmetic** — use
   `batch_added_wait()` to compute the real extra wait a request pays
   arriving mid-batch-window.
8. **(Production-gear) Method ordering** — put four steps of this
   chapter's latency-engineering method back into the correct order.

## Checking your work

`score_exercise_*()` functions built into both `starter.py` and
`solution.py` grade your work automatically. Run either file directly to
see a score report. `solution.py` is the fully filled-in reference and
scores a perfect total when run.
