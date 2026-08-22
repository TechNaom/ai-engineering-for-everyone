# Chapter 9 Project: Diagnose and Fix Girandole Regional EMS Network's Latency Problem

This project applies this chapter's latency-engineering method end to end,
on one concrete system you haven't seen before: real TTFT/TTLT diagnosis,
real sequential-versus-parallel latency arithmetic, a streaming decision,
an honest judgment call about when parallelism actually helps, and
incident classification.

## The scenario

Girandole Regional EMS Network is a fictional regional emergency-medical-
services dispatch operator. Its tool "DispatchAssist" reads a 911 call
transcript and runs four steps in order to help a dispatcher route the
call: extract symptoms from the transcript, classify severity from those
symptoms, recommend the appropriate unit type from the severity, and draft
a dispatch note from both the severity and the recommendation. Each step
genuinely needs the previous step's real output. Separately, for every
dispatch, DispatchAssist also runs two independent lookups (nearest
available ambulance, nearest hospital ER capacity) that don't depend on
each other or on the four-step chain. A separate nightly incident report
summarizes the day's dispatches for a shift supervisor to read the next
morning, with no live user waiting on it. Dispatchers have flagged that
DispatchAssist "feels slow" during a single dispatch; nobody has measured
which of this chapter's latency numbers is actually the problem yet.

## The task

Using `starter.py`, produce:

1. **Latency-fix plan design** — choose a fix approach
   (`stream_final_output`, `parallelize`, or `async_batch`) for each of
   DispatchAssist's three components, with real reasoning naming what
   makes each component the kind of component it is.
2. **Latency computation** — use the chapter's `sequential_latency()` and
   `parallel_latency()` to compute the four-step chain's real total time
   and the real time savings from parallelizing the two independent
   lookups, and write a finding explaining what the numbers show.
3. **Streaming decision** — use the chapter's `decide_streaming()` against
   the dispatch chain's real pipeline features to determine whether
   streaming would help.
4. **Parallelism-investment judgment** — decide whether adding more
   concurrent workers to the four-step dispatch chain specifically is
   actually a good use of engineering time, with real reasoning.
5. **Incident classification** — classify four of DispatchAssist's real
   incidents as correctly-streamed, correctly-parallelized, parallelism
   misapplied to a real dependency (this chapter's central failure shape,
   from the lesson's own TriagePath hook), or batching misapplied to live
   work.

## Why this project, not something more open-ended

This is the Chapter 9-specific version of the same shape Chapters 5-8's
projects used: not "build a production latency-monitoring pipeline" (that's
the kind of system a real engineering team assembles with real tooling),
but "apply this chapter's TTFT/TTLT diagnosis, dependency-mapping, and
technique-selection disciplines, correctly, to a system the lesson never
showed you the answer for" — including the harder judgment call of
recognizing when parallelism *doesn't* actually help, because a specific
chain's own real data dependencies rule it out regardless of available
compute.

## How to run it

```bash
python3 starter.py
```

Part 1's reasoning fields and Part 4's judgment are open-ended (there's
more than one defensible way to phrase them), so the script runs a
**structural self-check**: are all 3 fix types present with real
reasoning, are they the objectively correct type for each component, is
the latency computation correct, is the finding a real note and not a
placeholder, is the streaming decision correctly computed, is the
parallelism-investment judgment the objectively correct call for this
specific chain, and are all 4 incidents correctly classified. It does not
grade whether your reasoning prose matches the reference solution's exact
wording.

## How to check your work for real

1. Run the structural self-check above until it passes.
2. Compare your full response against `solution.py` — not to match its
   exact wording, but to check whether your fix-plan reasoning names the
   actual mechanism (a real data dependency versus genuine independence
   versus a deadline-tolerant offline job), and whether your latency
   finding correctly connects the numbers to which one a fix can and
   can't change.
3. Self-grade against `RUBRIC.md`.

## Files

- `starter.py` — the scenario, your response template, and the structural
  self-check.
- `solution.py` — one complete, valid reference response.
- `RUBRIC.md` — the grading criteria.
- `index.html` — the styled project page (same content as this file, for
  browser reading).
