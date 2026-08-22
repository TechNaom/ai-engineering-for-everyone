# Chapter 6 Interview Questions: LLM-as-Judge and Human-in-the-Loop Evaluation

Grouped by level — beginner, intermediate, senior, architect. Each includes
a strong answer, a red flag, a follow-up, and what the question actually
proves. This is the plain-text companion to `interview-questions.html`.

---

### 1. (Beginner) TicketRecap's Chapter 5 harness reported a perfect score right after a change that made summaries noticeably worse. Was the harness broken?

**Strong answer:** No — the harness scored everything it was built to
score correctly; every structured field still matched its golden label.
The gap wasn't a bug in the harness, it was a field with no scoring
method at all: the free-text summary has no single correct wording, so
nothing deterministic could ever grade it. That's structurally different
from Chapter 5's own Sable Ridge incident, where the golden set was too
small to cover a real case. Here, the golden set was fine — an entire
dimension of "is this good" was simply never being measured.

**Red flag:** Treats "the harness said 100%" as proof nothing could have
gone wrong, without distinguishing what the harness was actually built
to measure from what it wasn't.

**Follow-up:** "What's the smallest change to TicketRecap's harness that
would have caught this regression?"

**What this proves:** Understands that a correct, working harness can
still have blind spots by design, not just by bug — and that a blind
spot is a different failure shape from a coverage gap.

---

### 2. (Beginner) What does it mean to "calibrate" an LLM-as-judge, concretely?

**Strong answer:** Measuring whether the judge's scores actually agree
with a real human's, on a small, human-labeled reference set (a "gold
standard" dataset), before letting the judge run unsupervised on real
traffic. Concretely: a human scores 20-30 real cases against the
rubric, the judge scores the same cases, and an agreement rate is
computed. Only once that rate clears a stated trust bar does the judge
get used for real decisions.

**Red flag:** Describes calibration vaguely as "making sure the judge is
good" without naming a human-labeled reference set or a measured
agreement rate.

**Follow-up:** "What would you do if the judge's agreement rate came
back at 60%, below your trust bar?"

**What this proves:** Knows calibration is a measured process with a
real artifact (the reference set) and a real number (agreement rate),
not a one-time vibe check.

---

### 3. (Intermediate) A team scores their judge using the same model that generated the output being judged. What's the risk?

**Strong answer:** Self-preference bias — a judge model tends to favor
outputs written in its own style independent of actual quality, a
documented effect traced to the judge preferring text that's more
familiar (lower perplexity) to it, not text that's actually better.
Using the same model to both generate and grade its own output invites
the most direct version of this bias. The practical mitigation is
choosing a judge model distinct from the model under test where
possible — a different provider or family, or at minimum a more capable
model.

**Red flag:** Assumes a judge model is neutral by default, or doesn't
name self-preference bias specifically when asked about this exact
setup.

**Follow-up:** "Besides changing the judge model, what's a way to test
whether self-preference bias is actually affecting your scores?"

**What this proves:** Recognizes a specific, documented judge failure
mode rather than treating "LLM judge" as an unqualified black box.

---

### 4. (Intermediate) Your judge compares two candidate summaries side by side and picks a winner. What's a design flaw that could make its verdict meaningless?

**Strong answer:** Position bias — the judge's verdict can depend on
which candidate it saw first in the prompt, not which one is actually
better. The mitigation is mechanical: run every pairwise comparison in
both orders (A-then-B and B-then-A) and treat a flipped verdict as a
tie rather than a real preference, instead of trusting a single-order
comparison at face value.

**Red flag:** Doesn't mention testing comparisons in both orders, or
assumes a single side-by-side comparison is sufficient evidence of a
real preference.

**Follow-up:** "How would you detect verbosity bias in this same
judge, separately from position bias?"

**What this proves:** Understands that a judge's output format
(pairwise comparison, in this case) carries its own specific bias risk
that has to be tested for directly, not assumed away.

---

### 5. (Senior) Design a human-in-the-loop review policy for a system processing 50,000 cases a day, where reviewing everything is impossible. Walk through your approach.

**Strong answer:** Start from the cost/latency trade-off directly: every
human review step adds real time and money, so review should be
reserved for high-impact, uncertain, or regulated decisions, not run
everywhere. Build two complementary mechanisms — priority sampling that
routes low-confidence judge scores, high-stakes categories, and
user-flagged cases to a human first, and a small random baseline sample
(a backstop, not the primary mechanism) to catch what the priority
rules miss. Size the human review volume to actual reviewer capacity
(a concrete starting point: tens to a hundred cases a week, weighted
toward priority cases) rather than an arbitrary percentage of total
volume.

**Red flag:** Proposes either "review everything" (ignores the stated
cost/latency constraint) or "review nothing, trust the judge fully"
(ignores that a judge is a proxy, not a guarantee) instead of a
deliberately sized, triggered sampling policy.

**Follow-up:** "Six months in, your priority-sampling triggers haven't
caught a real failure the baseline sample did. What does that tell
you, and what do you change?"

**What this proves:** Can design a real, sized human-review policy
balancing cost against risk, not just state that "human review is
important" in the abstract.

---

### 6. (Senior) A judge was calibrated and trusted six months ago. Is it safe to assume it's still trustworthy today?

**Strong answer:** No — judges drift. A model update behind the judge,
a shift in the kind of cases coming through, or accumulated small
errors can move a judge's scores away from human judgment gradually
enough that nobody notices until a real mismatch surfaces. Trustworthy
judge operation requires periodic recalibration — regular human review
of a fresh sample, re-measuring agreement rate against current human
labels — not a one-time calibration treated as permanent.

**Red flag:** Treats calibration as a one-time gate passed once and
never revisited.

**Follow-up:** "What would trigger an unscheduled recalibration, outside
your regular cadence?"

**What this proves:** Understands that judge trustworthiness is a
property that has to be actively maintained, not a fact established
once and assumed to hold indefinitely.

---

### 7. (Architect) You're standardizing evaluation practice across an organization where several teams already have Chapter 5-style deterministic harnesses, and now want to add judge-based scoring for their free-text fields. What do you require?

**Strong answer:** Require every team to first confirm deterministic
scoring genuinely can't work for the specific field before reaching for
a judge — a judge is a fallback, not a default. Require an anchored
rubric with named, concrete levels, reused consistently across cases.
Require a judge model, where feasible, distinct from the model under
test. Require calibration against a real, human-labeled reference set
with a documented agreement-rate trust bar before any judge scores real
traffic unsupervised, plus a recalibration cadence, not a one-time
check. Require the judge to be folded into the existing harness as one
more scoring function (reusing Chapter 5's swappable interface and
persisted history), not built as a parallel, disconnected system.
Require a documented human-review sampling and escalation policy for
each feature's highest-stakes cases. This turns "we added an LLM judge"
from an unverified claim into an auditable, governed practice.

**Red flag:** Treats "add an LLM judge" as sufficient on its own,
without requiring calibration evidence, bias testing, or an integration
plan with the existing harness.

**Follow-up:** "How would you audit, org-wide, whether a team's judge is
actually still calibrated six months after launch?"

**What this proves:** Architect-level judgment — converts judge
adoption into required, auditable infrastructure and process, not a
one-off engineering choice left to each team's discretion.

---

### 8. (Architect) A team argues that since their judge reached 92% agreement with human labels at calibration time, they no longer need any human review in production. What's the risk in that reasoning?

**Strong answer:** A calibrated judge, even a well-calibrated one, is
still a proxy scored against a fixed reference set at one point in
time — it doesn't guarantee the same agreement rate holds for every
future case, especially outlier, high-stakes, or newly emerging case
types the reference set didn't include, and it doesn't account for
drift. A 92% agreement rate also means roughly 1 in 12 cases disagreed
with a human at calibration time — for high-stakes or regulated
decisions, that residual disagreement rate is exactly the reason a
sampled human-review backstop (low-confidence scores, high-stakes
categories, a random baseline) still belongs in the system, not because
the judge is untrustworthy, but because "well-calibrated" was never the
same claim as "never wrong."

**Red flag:** Accepts a single calibration number as permanent proof
that no ongoing human oversight is needed.

**Follow-up:** "What calibration number, if any, would be high enough to
justify removing human review entirely for this decision?"

**What this proves:** Can push back on a plausible-sounding
"the judge is good enough now" argument with the actual mechanism —
residual disagreement rate, drift, and reference-set coverage gaps —
rather than a generic "you should still have humans" response.

---

## Strategy Tips

- Ground every answer in the specific mechanism this chapter teaches
  (structural scoring gap versus coverage gap, anchored rubric, judge
  calibration against human labels, the four named bias types,
  cost-triggered human-review sampling), not just the phrase "we use an
  LLM judge" — interviewers probe past that phrase to "how do you know
  it's trustworthy, and what happens when it's wrong."
- For senior/architect questions, always name a concrete artifact (a
  reference set, an agreement-rate trust bar, a specific escalation
  trigger) rather than an abstract claim that "evaluation is important."
- If you're new to engineering interviews: it's fine to think out loud
  by naming which of this chapter's eight method steps a question is
  really asking about first, then reasoning from there.
