# Chapter 13 Project Rubric: Emberlyn Regional Transit Authority's Production LLM System Design

Grade your own filled-in design document against the six criteria below,
each worth up to 5 points (30 points total). See `README.md` for the full
business problem.

## 1. Architecture decisions, both components (0-5)

- **5:** Both components have a real job-to-be-done sentence naming who's
  waiting on the answer, a correctly-reasoned request path (CommuteNote:
  synchronous/streaming, someone's actively watching; MaintainNote:
  asynchronous, nobody's watching live), a real deterministic/
  nondeterministic split naming what gets pushed to a tool call, and an
  explicit architecture decision with real justification (not just
  "prompt with tool calling" stated without reasoning).
- **3:** Both architecture decisions are correct, but one or more
  supporting sections (request path, det/nondet split) are thin or
  generic.
- **0:** An architecture decision is missing, or is the wrong call given
  the stated requirements (e.g., proposing RAG for either component's
  actual data shape, or an agentic architecture neither task's shape
  requires).

## 2. System profiles and composition-depth arithmetic, both components (0-5)

- **5:** `self_check.py` passes cleanly on both components (all profile
  and depths fields filled in, and the depths correctly computed from the
  profile) AND the profile facts declared are the objectively correct
  ones for each component (CommuteNote: user_facing=True, traffic="high",
  real_time=True, reversibility="slow", multi_step=True; MaintainNote:
  user_facing=False, traffic="low", real_time=False,
  reversibility="slow", multi_step=True).
- **3:** `self_check.py` passes (the depths are arithmetically consistent
  with the stated profile), but one or more of the underlying profile
  facts themselves are debatable or not the strongest read of the
  business problem (for example, treating CommuteNote's `traffic` as
  "low," or missing that MaintainNote's `reversibility` is "slow" because
  of the compliance-record consequence, not "instant" just because a
  human reviews the draft).
- **0:** `self_check.py` fails on one or both components (missing
  section, unparseable block, or depths that don't match the declared
  profile).

## 3. CommuteNote's six chapter-specific plans (0-5)

- **5:** All six plans (evaluation, cost, latency, reliability,
  deployment, observability) are written at "full" depth and each names a
  real, specific mechanism from its own chapter (e.g., a real streaming
  decision tied to TTFT, a real circuit breaker on the disruption feed
  specifically, a real canary decision rule with a stated sample size) —
  not a generic restatement of "this needs full observability" with no
  mechanism named.
- **3:** All six plans are present and correctly at "full" depth, but two
  or more read as generic rather than naming CommuteNote's own specific
  mechanism.
- **0:** One or more plans are missing, or are written at the wrong depth
  for what Criterion 2's profile implies.

## 4. MaintainNote's six chapter-specific plans (0-5)

- **5:** All six plans are present, correctly mixed-depth (evaluation and
  observability at "full," the other four at "light"), and each "light"
  plan is defended with a real reason tied to MaintainNote's own actual
  facts (low traffic, no real-time exposure, no direct customer contact)
  rather than just labeled "light" with no justification — and each
  "full" plan correctly ties back to the `multi_step` fact specifically,
  not to a restated label.
- **3:** The depths are correct and present, but the reasoning for one or
  more "light" rows doesn't go beyond "this is internal, so it's fine."
- **0:** One or more plans are missing, or MaintainNote is scored as
  uniformly "light" or uniformly "full" across all six rows (missing the
  genuinely mixed result its own profile implies).

## 5. Cross-component synthesis (0-5)

- **5:** Section 3.1 names the specific profile facts (not labels) that
  drive the divergence between the two components; 3.2 proposes a real,
  concrete future change for each component and correctly identifies
  which profile fact it would flip and which depth decisions would
  change as a result; 3.3 names a real, specific shared-infrastructure
  risk (not a generic "communication is important" answer) and a real
  guard against it tied to Chapter 11's config/code separation or an
  equivalent concrete mechanism.
- **3:** All three subsections are present and reasonable, but one is
  generic rather than tied to a specific real fact or mechanism.
- **0:** One or more of the three subsections is missing or is a
  placeholder.

## 6. Overall document completeness and internal consistency (0-5)

- **5:** All 27 required sections are present (`self_check.py` confirms
  this mechanically); no section contradicts another (e.g., a component
  whose profile says `user_facing: False` but whose deployment plan
  discusses a customer-facing canary rollout); every "light" designation
  anywhere in the document is defended with a real fact, never left as an
  unexplained label.
- **3:** All sections present, but at least one internal
  inconsistency exists between a stated profile/depth and its own
  written plan.
- **0:** One or more required sections are missing entirely.

## Passing bar

**24/30 (80%)** or higher, with no single criterion scoring 0, is a
passing response for this chapter's own self-graded check — the same 80%
bar every project since Chapter 5's has used, at the scale this project's
six criteria (instead of five) call for.

## How this rubric was used to grade `solution/SOLUTION_DESIGN_DOCUMENT.md`

Run `python3 solution.py`. It passes the full structural self-check (all
27 sections present, both components' profile-to-depths arithmetic
correct). On the six qualitative criteria: both architecture decisions
are real and justified against each component's own actual data and
request-path facts (Criterion 1); both profiles use the objectively
strongest read of the business problem, including correctly identifying
MaintainNote's `reversibility` as "slow" from its regulatory-filing
consequence rather than assuming a review step makes everything
"instant" (Criterion 2); CommuteNote's six plans each name a real,
specific mechanism at full depth (Criterion 3); MaintainNote's six plans
correctly land as a genuine mix, with each "light" row defended by a
real, specific fact and both "full" rows tied explicitly to the
`multi_step` condition (Criterion 4); the cross-component synthesis names
real profile facts (not labels) for the divergence, a real concrete
future change for each component, and a real shared-infrastructure risk
with a concrete config/code-separation guard (Criterion 5); and the full
document is internally consistent with no contradiction between any
component's stated profile/depths and its own written plans
(Criterion 6) — a full 30/30 reference response.

## Why this rubric, and not a scored `starter.py`

A rubric requiring an actual working CommuteNote or MaintainNote pipeline
would be testing implementation skill this course doesn't teach at the
capstone level, not the architect-level composition judgment Module 6 is
actually about. The six criteria above deliberately mirror the shape
every project since Chapter 5's has used (objectively-checkable facts
graded by a script, open-ended reasoning graded by a rubric against a
reference response) — the genuine difference here, consistent with the
L4 "Architecture Challenge" tier's own no-scaffold, business-problem-only
scope, is that the checkable facts are a written document's structure and
arithmetic rather than a filled-in Python script's function calls, and
the reference response is a design document rather than a `solution.py`
holding all the answers. 24/30 (no criterion at 0) is set at the same
proportional bar (80%) as every project since Chapter 5's for the same
reason: passing requires getting every objectively-checkable fact right
and showing real, mechanism-specific reasoning on most of the judgment
calls, not restating this chapter's own worked QueueNote/StatusLine
example under new names.
