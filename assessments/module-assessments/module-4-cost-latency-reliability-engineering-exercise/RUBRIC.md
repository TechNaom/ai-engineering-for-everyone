# Module 4 Combined Assessment Rubric: Applied Cost/Latency/Reliability Engineering Exercise

Grade your own completed `starter.py` against the five criteria below,
each worth up to 4 points (20 points total). See `README.md` for the
full scenario.

## 1. Cost decision accuracy (0-4)

- **4:** `cost_cache_decision` is correctly `True` — the question is a
  real repeat, and 4 minutes since the tracking data last changed is
  well within the 15-minute cache TTL, so serving from cache is safe.
- **0:** `cost_cache_decision` is missing or incorrect.

## 2. Latency decision accuracy (0-4)

- **4:** `latency_streaming_decision` is correctly
  `"stream_final_output"` — RouteBrief's pipeline shows nothing until
  fully done and its real total latency (4.5s) exceeds the 1-second
  threshold, so streaming the final step is the correct call.
- **0:** `latency_streaming_decision` is missing or incorrect.

## 3. Reliability decisions accuracy (0-4)

- **4:** Both `reliability_fallback_decision` (correctly
  `"clear_failure"` — no secondary provider is configured, and the
  25-minute-old cached status is past the 20-minute staleness tolerance
  for shipment status, so neither a secondary model nor the stale cache
  qualifies, leaving an honest clear failure as the only remaining
  option) and `reliability_circuit_should_trip` (correctly `True` — 3
  consecutive failures at a threshold of 3) are correct.
- **2:** One of the two is correct.
- **0:** Both are missing or incorrect.

## 4. Cross-axis prioritization accuracy (0-4)

- **4:** `fix_priority_order` is correctly computed as
  `["latency_gap", "cost_gap", "reliability_gap"]` (scores 300, 150, 120
  respectively, ranked descending), and `fix_priority_justification`
  correctly references the actual computed scores — naming that
  `latency_gap` wins not because latency is inherently more important
  than reliability, but because its combination of real frequency
  (50/month) and real severity (6) produces the largest computed total
  impact this specific sprint, even though `reliability_gap` is
  individually more severe per incident (severity 8) at a much lower
  frequency (15/month).
- **2:** The order is correct, but the justification asserts a generic
  axis-ordering rule instead of referencing the real computed scores.
- **0:** `fix_priority_order` is incorrect, or the justification is a
  placeholder.

## 5. Cross-chapter synthesis quality (0-4)

- **4:** The full response correctly treats cost, latency, and
  reliability as three genuinely separate mechanisms applied to the same
  system (a caching decision, a streaming decision, and a
  fallback-plus-circuit-breaker decision, respectively) rather than
  conflating any two of them, and the Part 4 prioritization
  demonstrates real cross-axis reasoning — weighing frequency against
  severity across all three problems at once, the one task none of
  Chapters 8, 9, or 10's own individual projects tests alone.
- **2:** The three per-chapter decisions are correct, but the response
  doesn't clearly demonstrate reasoning that spans all three axes
  together.
- **0:** The response treats this as three disconnected chapter recaps
  with no real cross-axis synthesis.

## Passing bar

**16/20 (80%)** or higher, with no single criterion scoring 0, is a
passing response for this assessment's own self-graded check.

## How this rubric was used to grade `solution.py`

Run `python3 solution.py`. It passes the structural self-check with no
errors (6/6 — the cost decision correctly `True`, the latency decision
correctly `"stream_final_output"`, the reliability fallback decision
correctly `"clear_failure"`, the circuit breaker correctly tripping at
threshold, the priority order correctly `["latency_gap", "cost_gap",
"reliability_gap"]`, and the justification a real, descriptive note). On
the five judgment criteria: all three per-chapter decisions are computed
correctly (criteria 1-3); the Part 4 justification explicitly cites the
real computed scores (300, 150, 120) and correctly explains why
`latency_gap` wins on total impact despite `reliability_gap` being more
severe per incident (criterion 4); and the full response keeps all three
mechanisms distinct while demonstrating real cross-axis reasoning in Part
4 (criterion 5) — a full 20/20 reference response.
