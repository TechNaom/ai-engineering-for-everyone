# Chapter 1 Project Rubric: Diagnose BillBuddy's Stack Gaps

This chapter's project is a diagnosis-and-prioritization task (see
`README.md` for why this shape, not a build task, is the right first
project). Grade your own completed `starter.py` against the five
criteria below, each worth up to 4 points (20 points total).

## 1. Layer mapping accuracy (0-4)

- **4:** All six facts are mapped to six distinct stack layers, and
  each mapping is defensible on the fact's actual content (not just a
  plausible-sounding guess) — e.g., fact 3 (duplicate calls, no cost
  measurement) maps to Cost/Latency, not Reliability.
- **2:** Most (4-5) facts are mapped to the correct layer, or all six
  are mapped but one or two collide onto the same layer when the
  scenario clearly describes six distinct gaps.
- **0:** Most mappings are incorrect, or fewer than four facts are
  mapped to a valid layer ID at all.

## 2. Evidence quality (0-4)

- **4:** Each fact's `evidence` restates the specific mechanism from
  the scenario in the learner's own words (not copy-pasted verbatim
  from `starter.py`'s docstring), showing the evidence was actually
  understood, not just located.
- **2:** Evidence is present for all six facts but is copy-pasted
  verbatim or is too generic to show real understanding of the
  specific mechanism.
- **0:** Evidence is missing or is a placeholder for most facts.

## 3. Fix concreteness (0-4)

- **4:** Every fix is a specific, actionable engineering change (names
  a real technique: version control + review, a golden set, request
  de-duplication, retry-with-backoff, canary rollout, structured
  logging) — never a vague "be more careful" or "test more."
- **2:** Fixes are present for all six facts but some are vague or
  restate the problem rather than proposing a real change.
- **0:** Most fixes are missing, vague, or not actually engineering
  changes (e.g., "hire more people," "communicate better").

## 4. Prioritization reasoning (0-4)

- **4:** `PRIORITIZED_ORDER` uses all six layers exactly once, and
  `JUSTIFICATION` gives a real, specific reason for the ordering —
  referencing why some layers are gating (block safe iteration on
  others) versus merely valuable, the same reasoning the lesson's
  "no single layer is sufficient alone" point makes.
- **2:** The order is well-formed, but the justification is generic
  ("these are all important, roughly in this order") without real
  reasoning about dependencies between layers.
- **0:** `PRIORITIZED_ORDER` is missing, malformed, or the
  justification is missing or under 40 characters.

## 5. Completeness and self-check discipline (0-4)

- **4:** `python3 starter.py` passes the structural self-check with no
  errors, and the learner can explain in their own words why the
  self-check only verifies structure (completeness, distinct layers,
  non-trivial field lengths) and not the specific wisdom of any one
  fix — i.e., understands the difference between "well-formed" and
  "correct," and checked the latter by hand against `solution.py`.
- **2:** The self-check passes, but the learner cannot explain what it
  does and doesn't verify.
- **0:** The self-check does not pass.

## Passing bar

**16/20 (80%)** or higher, with no single criterion scoring 0, is a
passing diagnosis for this chapter's own self-graded check.

## How this rubric was used to grade `solution.py`

Run `python3 solution.py`. It passes the structural self-check with no
errors (all six facts mapped to six distinct layers, every evidence and
fix field well above the minimum length, `PRIORITIZED_ORDER` a valid
permutation of all six layer IDs, `JUSTIFICATION` well above 40
characters). On the four judgment criteria: layer mappings are each
directly traceable to the specific mechanism in the corresponding fact
(criterion 1); evidence restates the mechanism rather than quoting the
scenario verbatim (criterion 2); every fix names a specific, real
technique — versioned prompts with review, a golden set, request
de-duplication with cost instrumentation, bounded retry with a friendly
fallback, config-driven canary rollout, structured per-request logging
with a real-time monitor (criterion 3); and the prioritization
justification explicitly reasons about which layers gate safe iteration
on the others (Evaluation and Observability first) versus which are
valuable but non-gating (Deployment last) (criterion 4) — a full 20/20
reference diagnosis.
