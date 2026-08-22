# Chapter 13 Interview Questions: Capstone: Architecting and Shipping a Production LLM System

Grouped by level — beginner, intermediate, senior, architect. Each includes
a strong answer, a red flag, a follow-up, and what the question actually
proves. This is the plain-text companion to `interview-questions.html`.
Unlike Chapters 1-12's own interview questions, every question here is a
composition/judgment call across the prior eleven chapters' methods, not a
mechanism-recall question about any one of them alone.

---

### 1. (Beginner) A teammate says a new internal tool used by five employees, twice a week, "doesn't need any of the production engineering chapters, since it's not customer-facing." What's wrong with that reasoning?

**Strong answer:** "Not customer-facing" only tells you the `user_facing`
fact is false — it doesn't answer the other four facts that actually
drive each depth decision (traffic, real-time exposure, reversibility,
multi-step). It's true this system would land "light" on most or all of
the six rows, but it should still get Chapter 2's Design-Review Method in
full (which has no depth dial at all) and at least Chapter 5's
smoke-test-level evaluation discipline. "Doesn't need any of it" is a
different, wrong claim from "needs the light tier of most of it."

**Red flag:** Agrees the system needs literally zero engineering
discipline, or can't name that Chapter 2's method still applies
regardless of scale.

**Follow-up:** "What's the one thing this tool should still get, even at
five users a week?"

**What this proves:** Understands that "light" and "skip entirely" are
different answers, not the same thing said two ways.

---

### 2. (Beginner) Two systems both have low real-world traffic. One is a customer-facing chat widget shown to a small beta group; the other is an internal batch job. Why might they still need different depth decisions despite both being low-traffic?

**Strong answer:** Traffic is only one of five facts. The customer-facing
beta widget is still `user_facing`, so it likely still needs at least
some real evaluation depth and reliability consideration proportional to
who's actually seeing it — a real (if small) group of real customers
whose trust is at stake. The internal batch job might be lower stakes
per-item even at similar volume if its output is reviewed by a human
before being acted on. Traffic alone never fully determines the answer;
it only drives the cost-engineering decision on its own.

**Red flag:** Treats "low traffic" as sufficient by itself to justify
identical, minimal treatment for both systems.

**Follow-up:** "Which of the five facts, besides traffic, would you ask
about first for each of these two systems?"

**What this proves:** Doesn't collapse the composition decision down to
a single axis when multiple real facts are actually in play.

---

### 3. (Intermediate) You're handed a business requirement that's one sentence long: "build an assistant that drafts renewal-reminder emails for our insurance customers." What do you do first, before deciding anything about cost, latency, reliability, deployment, or observability?

**Strong answer:** Run Chapter 2's Design-Review Method first, in full —
restate the job-to-be-done, decide the request path (this sounds
async/offline, not something a customer is watching live), split
deterministic from nondeterministic work, and make the explicit
architecture decision. Only once that's real can you establish the
profile facts (user-facing? real-time? how reversible is a bad renewal
email once sent? single-step or chained?) that the other six chapters'
depth decisions actually depend on. Jumping straight to "what caching
strategy should this use" skips the step that would tell you whether
caching matters here at all.

**Red flag:** Starts reasoning about cost or latency controls before
establishing the architecture and the real profile facts.

**Follow-up:** "This system sends a real email to a real customer with
no human review step. Which profile fact does that change, and which
depth decisions does it push toward 'full'?"

**What this proves:** Applies the chapters in the right order, not just
recites that all of them exist.

---

### 4. (Intermediate) A stakeholder asks why a genuinely internal, non-customer-facing fraud-detection batch job should get "full" observability, arguing observability is really a customer-facing-system concern.

**Strong answer:** Observability's own depth decision uses the widest OR
of any row in this chapter's composition method — full if the pipeline
is multi-step, OR if traffic is high, OR if the system is user-facing —
any single one of those three is enough on its own. A fraud-detection
batch job is very plausibly multi-step (pattern extraction feeding risk
scoring) and high-volume even with zero customer exposure, and a missed
or wrong fraud flag is exactly the kind of slow-to-reverse error that can
go unnoticed for weeks without real tracing and a real predictive
monitor on the right signal. "Not customer-facing" narrows only the
`user_facing` input; it doesn't override the other two conditions that
can independently trigger "full."

**Red flag:** Agrees that internal systems categorically need less
observability, without checking the other two conditions.

**Follow-up:** "What's the specific signal you'd want a predictive
monitor tracking for this fraud-detection pipeline, and why not just its
aggregate error rate?"

**What this proves:** Understands observability's own rule is a
three-way OR, not gated on `user_facing` alone, and can connect that back
to Chapter 12's own TicketFlow incident (an aggregate error rate that
stayed flat through a real, live degradation).

---

### 5. (Senior) You inherit a system originally scoped as "light" across every one of the six depth rows — a small internal tool. Six months later, product wants to expose the same feature directly to customers with no changes to the underlying pipeline. Walk through what you'd actually do.

**Strong answer:** Re-run the whole composition pass against the new
profile — don't grandfather in any of the old "light" decisions just
because they passed review once. `user_facing` flips to true, which
likely pushes evaluation, latency engineering, reliability engineering,
and deployment pattern all toward "full" depending on the new real
traffic and reversibility facts; cost engineering's answer depends on the
new expected volume specifically, independent of the other rows. Before
shipping to real customers, you'd want a real golden-set evaluation
harness (not just the old smoke test), real reliability controls for a
now-live customer-facing dependency, and a real shadow-then-canary
rollout rather than the same "just push it" path that was fine for an
internal tool with forty tolerant dispatchers.

**Red flag:** Assumes the existing "light" build is already good enough
because it was correctly scoped once, without re-checking the new
profile.

**Follow-up:** "Which specific row would you prioritize building out
first, and why that one before the others?"

**What this proves:** Treats composition as an ongoing decision tied to
a system's real, current shape, not a one-time classification made at
launch and never revisited.

---

### 6. (Senior) Design the composition profile — and defend the resulting depth decisions — for a multi-step LLM pipeline that drafts a first-pass legal contract clause for internal counsel to review and edit before anything is sent externally.

**Strong answer:** `user_facing` is false (internal counsel sees it
first, always); `traffic` depends on the real firm's volume, but treat it
as low-to-moderate for a mid-size legal team; `real_time` is likely true
(a lawyer is waiting on the draft to start editing) but paired with
`user_facing=False`, which keeps latency-engineering "light" under this
chapter's rule, even though someone is watching a screen; `reversibility`
is effectively "instant" specifically because a human reviews and edits
before anything external happens — the human review step is the thing
that makes an imperfect draft cheap to fix; `multi_step` is likely true
(clause-type classification feeding drafting). Result: evaluation
depends on the multi-step fact alone and should be "full" (compounding
errors across two steps, even with a safety-net reviewer downstream);
cost and deployment likely land "light" given low-to-moderate traffic and
no direct customer exposure; observability lands "full" on the
multi-step condition alone, independent of the other rows.

**Red flag:** Assumes "a human reviews it before anything happens
externally" makes every row automatically "light," without separately
checking the multi-step condition that drives evaluation and
observability regardless of the review step.

**Follow-up:** "If this same tool later auto-sends routine clauses under
a certain dollar threshold without human review, which facts flip, and
which rows change as a result?"

**What this proves:** Can build and defend a full six-row composition
from a fresh business description, including correctly keeping some rows
"full" specifically because of the multi-step condition even when a human
safety net exists downstream.

---

### 7. (Architect) You're asked to set an organization-wide policy for how every new LLM feature gets scoped before a single line of code is written. What does that policy actually require?

**Strong answer:** Require Chapter 2's Design-Review Method to run in
full for every new feature, no exceptions for scale. Require the five
real profile facts (user-facing, traffic, real-time, reversibility,
multi-step) to be explicitly stated and reviewed, not assumed, before any
of the six depth decisions get made — and require each resulting "light"
or "full" decision to be written down with the specific fact that
justifies it, the same discipline an architecture decision record
demands: a real, durable reason, not a label. Require the whole profile
and its resulting decisions to be re-reviewed at any point the system's
real exposure changes (new user base, new traffic tier, a review step
removed), not just once at initial launch. The policy's actual job is
making the org's engineers ask the right five questions consistently,
not handing down a single fixed checklist every team runs identically.

**Red flag:** Proposes a single org-wide checklist applied uniformly to
every system, or skips requiring the underlying facts to be reviewed
before the depth decisions are made.

**Follow-up:** "How would you audit, org-wide, whether a team's stated
profile facts for a shipped system are actually still true six months
later?"

**What this proves:** Architect-level judgment — converts a personal
scoping habit into a governed, auditable organizational practice that
holds up across many different teams and systems, not just the two this
chapter walked through.

---

### 8. (Architect) A team wants to skip a full golden-set evaluation harness for a new multi-step, high-traffic, user-facing feature, arguing they'll "just monitor it closely in production and fix issues as they come up." Evaluate that plan using this chapter's own composition logic.

**Strong answer:** Under this chapter's rule, evaluation depth is "full"
if the system is user-facing, OR hard to reverse, OR multi-step — this
feature triggers all three independently, which is about as strong a
signal as the composition method produces for any single row. Relying on
production monitoring alone substitutes Chapter 12's observability (which
this system also needs in full, for the same reasons) for Chapter 5's
evaluation, but the two answer different questions: observability tells
you something is wrong after real customers have already experienced it;
a golden-set harness is what catches a regression before it ships at all.
"Monitor closely and fix issues as they come up" is a real plan for
Chapter 12's job, not a substitute for Chapter 5's — the right response
is both, not one instead of the other, especially given this system
independently triggers "full" on both rows.

**Red flag:** Accepts that strong production monitoring alone covers for
skipping pre-ship evaluation, or doesn't distinguish what each discipline
actually catches and when.

**Follow-up:** "If this team is genuinely resource-constrained and can
only build one of the two well right now, which would you have them build
first, and what real risk are they accepting by delaying the other?"

**What this proves:** Understands that "full" depth decisions on two
different rows are not interchangeable with each other, even though both
ultimately protect the same real users — architect-level judgment means
knowing which discipline actually closes which gap, not treating "we're
watching it closely" as a universal substitute for any pre-ship
discipline.

---

## Strategy Tips

- Ground every answer in the five real profile facts (user-facing,
  traffic, real-time, reversibility, multi-step) and name which specific
  fact or combination drives the row in question — interviewers at this
  level are listening for "why this row, why this system," not a
  recitation of every mechanism this course has taught.
- For senior/architect questions, always defend a "light" decision with a
  real fact, the same way you'd defend a "full" one — a strong answer
  never treats "light" as a shortcut that doesn't need justifying.
- If you're new to architecture interviews: it's fine to think out loud by
  naming which of the five profile facts you'd need to ask about first for
  an unfamiliar system, then reasoning row by row from there — most
  composition questions map cleanly onto "which facts apply, and which
  rows do they trigger."
