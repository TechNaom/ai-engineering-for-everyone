# Chapter 11 Interview Questions: Deployment Patterns for LLM Applications

Grouped by level — beginner, intermediate, senior, architect. Each includes
a strong answer, a red flag, a follow-up, and what the question actually
proves. This is the plain-text companion to `interview-questions.html`.

---

### 1. (Beginner) Hartwell's RecapCast rolled a new prompt template to all twelve regional feeds at once, with no observation stage first. What went wrong with that policy?

**Strong answer:** The change went from "an engineer wrote it" straight
to "every real viewer sees it," with no stage in between where the
change's actual behavior could be checked against real data first. A
shadow run would have caught the period-in-abbreviation truncation bug
against real broadcast data with zero viewers exposed; even a small
canary slice (one region first) would have limited a bug that slipped
past shadowing to a fraction of the audience instead of all of it at
once. Treating "it's just a prompt tweak" as inherently low-risk is the
same mistake as skipping a code review because a change "looks small."

**Red flag:** Treats the incident as bad luck ("nobody could have caught
that edge case") rather than a missing process step that exists
specifically to catch edge cases before they're user-facing.

**Follow-up:** "What's the difference between what a shadow stage would
have caught here versus what a canary stage would have caught?"

**What this proves:** Understands that exposure to real users is a real,
controllable dial, not an all-or-nothing switch.

---

### 2. (Beginner) What's the difference between shadow deployment and a canary rollout?

**Strong answer:** Shadow deployment sends real traffic to a new version
alongside the current one, but never returns the new version's output to
anyone — it's pure observation, zero user risk, useful for catching a
correctness or formatting break before any real user could ever see it.
A canary rollout actually serves the new version's real output to a
small slice of real users, which is riskier than shadowing but answers a
question shadowing can't: how do real users actually respond to this
change. Shadow first, then canary, is the natural order — not because
canary is optional, but because it answers a different question than
shadowing does.

**Red flag:** Uses "shadow" and "canary" interchangeably, or describes
either one without mentioning whether real users ever see the new
version's output.

**Follow-up:** "If a shadow run has been completely clean for two weeks,
is a canary stage still necessary? Why?"

**What this proves:** Has the basic vocabulary this whole chapter's
deployment-staging logic depends on.

---

### 3. (Intermediate) Design a real promotion/rollback rule for a canary rollout, instead of "watch it and see."

**Strong answer:** A real rule needs three parts. First, a minimum
sample size before any decision is trusted — an under-powered sample
should return "hold," not force a premature promote or rollback call.
Second, a rollback condition stated as a real ratio against a known
baseline — for example, error rate more than 2x the baseline, or p95
latency more than 1.3x the baseline — triggered by exceeding, not merely
reaching, the ceiling. Third, a promote condition for the comfortably
good case (matching or beating baseline on both signals), with anything
in between staying at "hold" rather than being forced into a binary
promote-or-rollback choice.

**Red flag:** Describes only "watch the metrics and decide," without a
stated sample-size floor or a real numeric ceiling relative to a
baseline.

**Follow-up:** "Why does the rule need a `min_sample_size` gate at all —
what goes wrong without one?"

**What this proves:** Can turn a vague monitoring intention into an
actual, statable decision rule.

---

### 4. (Intermediate) A team's canary decision function has only two possible outputs: promote or rollback. What's the problem with that design?

**Strong answer:** It forces a decision on data that may not be decisive
yet. A small or still-accumulating canary sample can look clean by
chance or look bad by noise — neither outcome should be trusted the same
way a full-sample result would be. A third outcome, "hold" (stay at
current traffic, keep collecting, decide again later), is a real,
necessary state a canary policy has to support — collapsing it into a
forced binary choice means the function will eventually promote (or
roll back) on genuinely insufficient evidence, which defeats the whole
purpose of gating the decision on real data in the first place.

**Red flag:** Argues that a slightly-too-small sample is "probably fine
to decide on anyway," without naming what could go wrong.

**Follow-up:** "How would you decide what a reasonable `min_sample_size`
is for a specific feature?"

**What this proves:** Understands that a decision rule's job includes
recognizing when it doesn't yet have enough information to decide.

---

### 5. (Senior) Design the deployment process for a new prompt template shipping to a live, real-time, user-facing LLM feature with a single model provider.

**Strong answer:** Start with a shadow stage: run the candidate template
against real production traffic, discard its output, and compare it
against the current template's real responses for a meaningful window —
this catches a formatting or correctness break with zero user risk.
Once shadowing is clean, move to a canary: a small, real traffic slice
(a single region, a single customer segment, a fixed percentage), with a
stated decision rule — a minimum sample size, a real error-rate ceiling
and latency-regression ceiling relative to the current template's own
baseline, and "hold" as a valid outcome for data that isn't decisive
yet. Only promote to full rollout once the canary has cleared its full
sample cleanly. Separately, keep the template itself in a config surface
isolated from any routing or dispatch logic, so a rollback (triggered by
a real, pre-declared signal, not a live judgment call) can revert the
template alone without needing to reconstruct anything else by hand.

**Red flag:** Proposes only a canary stage without shadowing first, or
proposes shipping straight to 100% "since it's a low-risk prompt
change" without any staged exposure at all.

**Follow-up:** "How would you decide the canary's minimum sample size and
its error-rate and latency ceilings for this specific feature?"

**What this proves:** Can design a complete, staged deployment process
rather than reaching for one stage as if it solved the whole problem
alone.

---

### 6. (Senior) A live-measured comparison of two request configurations against the same locally installed model showed roughly 2.1x higher latency for the "canary" configuration, but the sample was only 5 real calls per side. How should that result affect a real canary decision?

**Strong answer:** The 2.1x ratio is a real, honestly measured number,
and if it held at a real production sample size, it would clearly
exceed a typical 1.3x latency-regression rollback ceiling. But 5 calls
per side is not a large enough sample to trust that ratio as
representative — a well-designed canary decision function should
recognize this and return "hold," not act on an under-powered result as
if it were conclusive. The honest takeaway isn't "rollback" or
"promote" — it's "this result is suggestive, but the sample needs to
grow before any promote/rollback decision can be trusted."

**Red flag:** Treats a 5-sample result as immediately actionable in
either direction (either dismissing it as noise with no further
investigation, or triggering a rollback on 5 data points as if that were
a production-scale finding).

**Follow-up:** "What real production sample size would you want before
trusting a canary's latency comparison, and why that number?"

**What this proves:** Reasons correctly about statistical confidence at
small sample sizes, and applies a canary decision rule's own
sample-size gate rather than overriding it with intuition.

---

### 7. (Architect) You're setting deployment standards across an organization running dozens of LLM-powered features. What do you require?

**Strong answer:** Require every user-facing behavior change to pass
through a shadow stage (real traffic, discarded output) before any real
user is exposed, followed by a canary stage with a stated, numeric
promotion/rollback rule — no "watch it and see." Require every rollback
trigger to be a real, pre-declared signal (an error-rate multiple, a
latency-regression ratio, or an explicit manual override), never an
improvised judgment call during an incident. Require every team to
document, in advance, exactly what state a change can touch (prompt/
template, model version, routing/threshold config) and confirm a clean
revert path exists for each — with a standing audit for config surfaces
that have quietly accumulated structural, code-adjacent logic over time,
since that's the exact gap RecapCast's own incident revealed. Require
genuinely config-shaped changes (prompt text, thresholds, routing
weights) to be deployable independently of code, with review scaled to
match — proportionate, not skipped, and not forced through a full
code-review cycle when it isn't actually code.

**Red flag:** Proposes a single blanket policy ("always canary
everything the same way") instead of requiring per-change judgment about
whether staging is proportionate to the actual behavior change involved.

**Follow-up:** "How would you audit, org-wide, whether a team's config
files have quietly started holding real routing or dispatch logic
alongside simple values?"

**What this proves:** Architect-level judgment — converts ad hoc,
copy-pasted deploy scripts into a governed, staged, measured deployment
practice that scales blast-radius control to match the risk of each
actual change.

---

### 8. (Architect) A team proposes running every single change — including a reviewed, one-character, non-behavioral text correction — through the same shadow-then-canary staging used for a brand-new model version. How do you respond?

**Strong answer:** Push back on applying full staging universally.
Shadow and canary stages exist to answer a specific, real question: how
does a genuine behavior change perform against real traffic before full
exposure. A reviewed, non-behavioral text correction has no new behavior
for either stage to observe — running it through the same pipeline adds
real deploy-pipeline latency and engineering overhead for a risk that
doesn't exist there, the same judgment this chapter applied to
Vellcross's own disclaimer-footer typo fix. The right response is
requiring a real justification (a genuine behavior change, not just "any
change at all") before mandating full staging, not a blanket policy in
either direction — full staging for everything wastes real engineering
time, and no staging for anything reintroduces exactly RecapCast's own
failure mode.

**Red flag:** Either approves staging everything uniformly without
asking whether there's any new behavior to observe, or argues staging
should be skipped broadly, missing that it's the right tool for any
change with real, untested behavior.

**Follow-up:** "What's the real cost of forcing every change through
full staging, beyond just extra pipeline time?"

**What this proves:** Applies the staging-fit judgment at the
organizational level, not just within one project — knows a good pattern
misapplied universally becomes its own maintenance and velocity problem.

---

## Strategy Tips

- Ground every answer in a specific mechanism this chapter teaches
  (shadow observation with discarded output, a canary's real promote/
  hold/rollback rule, a rollback's pre-declared trigger and restorable
  state, config-vs-code separation), not just the phrase "deploy
  carefully" — interviewers probe past that phrase to "which specific
  failure mode does this technique prevent, and at what stage?"
- For senior/architect questions, always name a concrete mechanism (why
  a minimum sample size matters, why a rollback trigger has to be
  pre-declared, why bundling structural logic into a config file breaks
  a clean revert) rather than an abstract claim that "deployments should
  be safe."
- If you're new to engineering interviews: it's fine to think out loud by
  naming which of this chapter's four disciplines (shadow, canary,
  rollback, config-vs-code) a question is really asking about first, then
  reasoning from there — most deployment questions map cleanly onto one
  or a combination of the four.
