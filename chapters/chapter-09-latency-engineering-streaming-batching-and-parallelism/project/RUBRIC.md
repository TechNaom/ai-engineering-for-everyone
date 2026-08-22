# Chapter 9 Project Rubric: Diagnose and Fix Girandole Regional EMS Network's Latency Problem

Grade your own completed `starter.py` against the five criteria below,
each worth up to 4 points (20 points total). See `README.md` for the full
scenario.

## 1. Latency-fix plan design quality (0-4)

- **4:** All 3 components have the correct `fix_type`
  (`sequential_dispatch_chain` `stream_final_output`;
  `independent_location_lookups` `parallelize`; `nightly_incident_report`
  `async_batch`), and each `reasoning` names the actual mechanism (a real
  data dependency that caps what a fix can touch, versus genuine
  independence, versus a deadline-tolerant offline job) rather than a
  restatement of the label ("this one needs parallelize because it's
  independent").
- **2:** All 3 fix types are correct, but one or more reasoning fields
  are generic rather than naming the specific mechanism.
- **0:** A fix type is incorrect, or a reasoning field is
  missing/placeholder.

## 2. Latency computation and finding (0-4)

- **4:** `chain_total_latency` and `lookup_parallel_savings` are both
  correctly computed (3.8 and 0.5 respectively); `latency_finding`
  correctly states that the chain total is fixed by real dependencies and
  cannot be parallelized away, while the lookup savings is a genuine
  parallelism win because those two steps are actually independent.
- **2:** Both numbers are computed correctly, but the finding doesn't
  name which number a fix can and can't change or why.
- **0:** Either latency figure is computed incorrectly, or the finding is
  a placeholder.

## 3. Streaming-decision accuracy (0-4)

- **4:** `streaming_decision` is correctly `"stream_final_output"` — the
  dispatch chain shows nothing until it's fully done and the true total
  latency (3.8s) exceeds the 1-second threshold, so streaming the final
  step is the correct call under this chapter's own decision rule.
- **2:** A decision is provided but doesn't correctly apply the rule
  (e.g., says streaming wouldn't help despite the chain showing nothing
  until done and exceeding the threshold).
- **0:** `streaming_decision` is missing or clearly wrong.

## 4. Parallelism-investment judgment (0-4)

- **4:** `should_parallelize_chain` is correctly `False`, and
  `chain_parallelism_reasoning` correctly explains that each of the four
  steps needs the previous step's real output, so no amount of added
  concurrency shortens one dispatch's own chain — the real fix for this
  specific chain is streaming or shrinking each step's own work, not more
  workers.
- **2:** The `False` value is correct, but the reasoning doesn't connect
  it to the chain's actual dependency structure (e.g., a generic "more
  workers is risky" statement instead of naming the real dependency
  chain).
- **0:** `should_parallelize_chain` is `True`, missing the central honest
  point of this chapter's parallelism section: a genuinely sequential
  chain cannot be sped up by adding concurrency, no matter how much is
  available.

## 5. Incident classification accuracy (0-4)

- **4:** All 4 incidents are correctly classified — incident_1 as
  `streaming_correctly_applied` (streaming the final step fixed perceived
  responsiveness without changing total time), incident_2 as
  `parallelism_correctly_applied` (the two genuinely independent lookups
  ran concurrently for a real time savings), incident_3 as
  `parallelism_misapplied_to_dependency` (more workers added to a
  genuinely sequential chain, with no improvement — this chapter's
  central failure shape, from the lesson's own TriagePath hook), and
  incident_4 as `batching_misapplied_to_live_work` (a deadline-tolerant
  overnight report incorrectly treated as needing sub-second real-time
  performance).
- **2:** Three of four incidents are correctly classified.
- **0:** Two or more incidents are misclassified.

## Passing bar

**16/20 (80%)** or higher, with no single criterion scoring 0, is a
passing response for this chapter's own self-graded check.

## How this rubric was used to grade `solution.py`

Run `python3 solution.py`. It passes the structural self-check with no
errors (10/10 — all 3 fix types correct with real reasoning, both latency
figures correct, the streaming decision correctly
`"stream_final_output"`, the parallelism-investment judgment correctly
`False`, and all 4 incidents correctly classified). On the five judgment
criteria: the fix-plan reasoning for each component names the actual
dependency-versus-independence-versus-deadline-tolerance mechanism rather
than restating the label (criterion 1); the latency finding states both
figures and correctly attributes which one a fix can and can't touch
(criterion 2); the streaming decision correctly applies the
shows-nothing-until-done-and-exceeds-threshold rule (criterion 3); the
parallelism-investment reasoning correctly ties `False` to the chain's
specific four-step dependency structure rather than a generic
concurrency-is-risky claim (criterion 4); and all 4 incidents are
classified against the objective facts in their descriptions, including
correctly naming incident_3 as the same parallelism-misapplied-to-
dependency shape the lesson's own TriagePath hook demonstrated (criterion
5) — a full 20/20 reference response.
