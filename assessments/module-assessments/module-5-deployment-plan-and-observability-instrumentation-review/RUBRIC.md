# Module 5 Combined Assessment Rubric: Deployment-Plan + Observability-Instrumentation Review

Grade your own completed `starter.py` against the five criteria below,
each worth up to 4 points (20 points total). See `README.md` for the
full scenario.

## 1. Canary decision accuracy (0-4)

- **4:** `deployment_canary_decision` is correctly `"rollback"` — the
  canary's error rate (9/300 = 3%) is three times the 1% baseline, well
  past the 2x rollback ceiling, at a full 300/300 sample (large enough to
  trust the result). Its 610ms p95 stays under the separate 650ms
  latency-regression ceiling (1.3x of the 500ms baseline), but the
  error-rate ceiling alone is sufficient to trigger rollback under this
  chapter's OR-based rule — only one signal needs to breach its ceiling.
- **0:** `deployment_canary_decision` is missing or incorrect.

## 2. Rollback-restorability accuracy (0-4)

- **4:** `deployment_rollback_restorability` is correctly
  `"not_cleanly_restorable"` — structural routing state bundled into the
  same config surface as a simple template value, with no versioned
  history to revert to, is exactly the RecapCast-shaped gap Chapter 11's
  rollback section warns against, correctly identified here in a fresh
  fixture.
- **0:** `deployment_rollback_restorability` is missing or incorrect.

## 3. Predictive-alert decision accuracy (0-4)

- **4:** `observability_alert_decision` is correctly `"watch"` — the most
  recent reading (2.9%) is still under the 5% hard ceiling, but the
  window's real rising trend (a positive slope over the 0.004 rising-
  slope threshold) correctly triggers the predictive case rather than
  staying silent until a reactive threshold is crossed.
- **0:** `observability_alert_decision` is missing or incorrect.

## 4. Cross-module prioritization accuracy (0-4)

- **4:** `review_priority_order` is correctly computed as
  `["observability_trend_gap", "canary_rollback_gap"]` (scores 120 and
  42 respectively, ranked descending), and
  `review_priority_justification` correctly references the actual
  computed scores — naming that `observability_trend_gap` wins not
  because observability is inherently more urgent than a deployment
  rollback, but because its combination of real frequency (40/month) and
  real severity (3) produces a larger computed total impact than
  `canary_rollback_gap`'s combination of lower frequency (6/month) and
  higher per-incident severity (7).
- **2:** The order is correct, but the justification asserts a generic
  module-ordering rule instead of referencing the real computed scores.
- **0:** `review_priority_order` is incorrect, or the justification is a
  placeholder.

## 5. Cross-chapter synthesis quality (0-4)

- **4:** The full response correctly treats deployment risk (Chapter 11)
  and observability risk (Chapter 12) as two genuinely separate
  mechanisms applied to the same system (a canary promote/hold/rollback
  decision plus a rollback-restorability check, versus a predictive
  trend-based alert decision), rather than conflating either with the
  other, and the Part 4 prioritization demonstrates real cross-module
  reasoning — weighing frequency against severity across both problems
  at once, the one task neither Chapter 11's nor Chapter 12's own
  individual project tests alone.
- **2:** The three per-chapter decisions are correct, but the response
  doesn't clearly demonstrate reasoning that spans both modules together.
- **0:** The response treats this as two disconnected chapter recaps with
  no real cross-module synthesis.

## Passing bar

**16/20 (80%)** or higher, with no single criterion scoring 0, is a
passing response for this assessment's own self-graded check.

## How this rubric was used to grade `solution.py`

Run `python3 solution.py`. It passes the structural self-check with no
errors (5/5 — the canary decision correctly `"rollback"`, the rollback-
restorability check correctly `"not_cleanly_restorable"`, the predictive-
alert decision correctly `"watch"`, the review-priority order correctly
`["observability_trend_gap", "canary_rollback_gap"]`, and the
justification a real, descriptive note). On the five judgment criteria:
all three per-chapter decisions are computed correctly (criteria 1-3);
the Part 4 justification explicitly cites the real computed scores (120
and 42) and correctly explains why `observability_trend_gap` wins on
total impact despite `canary_rollback_gap` being more severe per
incident (criterion 4); and the full response keeps the deployment and
observability mechanisms distinct while demonstrating real cross-module
reasoning in Part 4 (criterion 5) — a full 20/20 reference response.

## Why this rubric, and not a broader "build a full deployment-and-observability platform" bar

Same reasoning as `quality-audits/chapter-12-audit.md`'s Module 5
combined-assessment decision section: this rubric tests synthesis across
Chapters 11 and 12's own already-taught decision functions, applied
together to a single new system, not a re-teaching of either chapter's
own content at chapter depth a second time, and not an infrastructure-
engineering exercise this course was never designed to grade. 16/20 (no
criterion at 0) mirrors Module 4's own passing bar exactly, for the same
reason: passing requires getting every objectively-checkable fact right
and demonstrating real cross-module reasoning on the one genuinely new
task (Part 4), not reciting either chapter's own lesson content back
verbatim.
