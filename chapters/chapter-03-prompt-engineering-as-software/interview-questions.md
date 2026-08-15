# Chapter 3 Interview Questions: Prompt Engineering as Software

Grouped by level — beginner, intermediate, senior, architect. Each includes
a strong answer, a red flag, a follow-up, and what the question actually
proves. This is the plain-text companion to `interview-questions.html`.

---

### 1. (Beginner) In the lesson's hook, Priya's tone edit to ReplyForge broke the returns_refund category but worked fine for the other three. Was that a model bug?

**Strong answer:** No — it was a process failure. The instruction
itself ("warm and casual") was reasonable, and the model followed it;
what broke was that nobody checked what else that instruction was
composed with before it shipped. The returns_refund category composed
the new tone alongside a required, verbatim refund-window disclaimer,
and "sound like texting a friend" created real pressure to paraphrase
or soften that disclaimer. The fix isn't a smarter model or a more
carefully worded instruction — it's the missing safeguards: a version
anyone could roll back to, a check against every composed category
(not just the two the engineer happened to test), and a second person
reading the diff.

**Red flag:** Blames the model for "not understanding" the disclaimer
was important, rather than identifying the missing process safeguards
that would have caught this before it shipped.

**Follow-up:** "Name the one category-specific check that would have
caught this before the two-ticket spot check did not."

**What this proves:** Understands the chapter's core distinction —
a reasonable instruction can still cause a serious incident when the
process around changing it has no safeguards.

---

### 2. (Beginner) What does it concretely mean to say "a prompt is a versioned software artifact," per this chapter?

**Strong answer:** It means every change to a prompt in production is a
new, named revision with a record of what changed, why, and who
approved it — not a live string edited in place. Given any prompt in
production right now, you should be able to say exactly what it said an
hour ago, a week ago, and why it changed in between, the same property
`git log` gives you for code. In ReplyForge's incident, the base tone
string was mutated directly in the deployed config with no version
anyone could name — that's the specific gap "versioned" closes.

**Red flag:** Describes "versioned" as just "having a backup copy" or
"saving old drafts," without the review/rollback/traceability
properties that make it a real software-engineering discipline rather
than a filing habit.

**Follow-up:** "What's the difference between versioning a prompt and
just keeping a changelog comment at the top of the file?"

**What this proves:** Has internalized the chapter's central mental
shift, not just memorized the word "versioned."

---

### 3. (Intermediate) Why does this chapter recommend composing a prompt from named, separately owned pieces instead of one long string?

**Strong answer:** A single undifferentiated block of text hides which
concerns are actually independent — in ReplyForge's incident, the base
tone instruction and the legally required refund disclaimer lived in
the same paragraph, so a change aimed at tone silently affected the
disclaimer too, and the diff showed the whole paragraph changing rather
than one isolated concern. Composing the prompt from separately named,
separately versioned pieces (a base template, category blocks, a
disclaimer block owned by compliance) means a diff shows exactly one
piece changing, and pieces with different owners and different change
cadences can actually be reviewed and changed independently — the same
reason a codebase is split into functions and modules instead of one
file.

**Red flag:** Describes composition purely as a readability preference
("it's easier to read"), missing the actual mechanism — that it
prevents one change from silently affecting unrelated, load-bearing
content.

**Follow-up:** "If you inherited a single-string prompt with no
composition structure today, what would you split first?"

**What this proves:** Understands composition as a structural safeguard
against exactly the failure mode the lesson's hook demonstrates, not
just a style preference.

---

### 4. (Intermediate) A teammate says prompt content and application code can live in the same files, since "it's all just part of the codebase anyway." What's the gap in that reasoning?

**Strong answer:** Prompt content and application logic have different
owners and different change cadences — a support lead should be able to
propose a tone change as a reviewable diff without needing engineering
access or a code deploy, and an engineer should be able to add a tool
schema without touching prompt wording. Mixing them into the same files
means every prompt change requires a code deploy, which blocks
non-engineers from proposing changes and removes the ability to do a
staged rollout of the prompt alone (a fraction of traffic, watched,
before scaling up) — exactly the staged-exposure step ReplyForge's
incident skipped entirely by shipping to 100% at once.

**Red flag:** Argues purely from a "one repo is simpler" convenience
standpoint without addressing ownership, review-path, or staged-rollout
implications.

**Follow-up:** "What's the concrete rule of thumb this chapter gives for
telling whether prompt and code are too tightly coupled?"

**What this proves:** Understands separation as an operational
capability (staged exposure, non-engineer ownership), not just a
folder-structure preference.

---

### 5. (Senior) Your team already runs a before/after check on every prompt change before it ships. A colleague argues a second person reading the diff is now redundant. How do you respond?

**Strong answer:** A before/after output check only tells you what
happened in the specific cases you happened to test — it can't reason
about why a change might regress something you didn't think to test. A
diff review catches risks by inspecting the change itself: does it
alter the output contract, does it shift instruction priority, does it
weaken a guardrail — the same "weakened guardrail" pattern that broke
ReplyForge's disclaimer, visible in the diff to a reviewer looking for
it, independent of whether the two test tickets that were run happened
to expose it. The two checks catch different classes of failure; one
doesn't substitute for the other, the same way a passing test suite
doesn't substitute for code review.

**Red flag:** Treats "we already test it" as sufficient, without
recognizing that a before/after check is bounded by the test cases
chosen, while a diff review reasons about the change's mechanism
directly.

**Follow-up:** "Give a concrete example of a regression a before/after
check on 4 categories would miss, but a diff review would catch."

**What this proves:** Can articulate why two safeguards that look
similar on the surface (both "checking a change before it ships") catch
genuinely different classes of failure.

---

### 6. (Senior) You're asked to design the minimum viable prompt-change process for a team that currently edits live prompt strings directly with zero process. What do you require first, and in what order?

**Strong answer:** Follow this chapter's ordered checklist, because the
order matters — skipping a step is exactly how incidents like
ReplyForge's happen. First, stop editing live strings: every change
becomes a new, named version with a commit message. Second, split any
undifferentiated prompt text into named, separately owned pieces so a
future diff shows exactly what changed. Third, for any change, identify
every place the changed piece is composed into, not just the one that
prompted the change. Fourth, run a before/after check against a
representative case from each of those places. Fifth, get a second
person to read the diff against a short checklist (output-contract
changes, instruction-priority shifts, weakened guardrails). Sixth, ship
progressively — a small percentage of traffic first, watched, before a
full rollout. Starting anywhere else (e.g., jumping straight to
automated testing before basic versioning exists) skips the
foundational safeguard everything else depends on.

**Red flag:** Proposes starting with heavyweight tooling (a full CI
pipeline, an LLM-as-judge evaluation harness) before the basic
versioning and composition habits are in place — over-engineering the
advanced layer while skipping the foundational one.

**Follow-up:** "Which single step, if a team could only adopt one this
quarter, would prevent the most incidents, and why?"

**What this proves:** Can prioritize and sequence a process rollout
realistically, not just recite the six steps out of order.

---

### 7. (Architect) Design a lightweight "prompt change request" template your organization requires before any prompt change reaches production, across multiple teams with different risk profiles. What does it require, and why?

**Strong answer:** Require, at minimum: (1) the proposed diff itself,
against a named, versioned baseline, never a live-string edit; (2) a
commit message stating what changed and why, in the same style as a
code commit, not "update prompt"; (3) an explicit list of every place
the changed piece is composed into, derived from the actual template
structure, not asserted from memory; (4) a before/after comparison
against a representative case from each of those places; (5) a
second-reviewer sign-off against a short checklist (output-contract
changes, instruction-priority shifts, weakened guardrails,
unexpected interactions with a nearby required block); (6) a rollout
plan naming the staged percentages, not "ship to everyone." For
higher-risk teams (anything composing a legally required disclaimer or
regulated language), require the second reviewer to be a
compliance-designated approver specifically, not just any engineer —
mirroring this chapter's own access-control point. Keep the template
short enough to fill out in minutes for a one-line tone tweak, but make
every field mandatory regardless of how small the change looks —
Priya's edit looked small too.

**Red flag:** Proposes a one-size-fits-all process with no way to scale
reviewer authority to the actual stakes of the change (e.g., no
distinction between a routine wording tweak and a change touching a
regulated disclaimer), or proposes something so heavyweight that teams
route around it.

**Follow-up:** "How would you detect, after the fact, that a team
bypassed this process and edited a live prompt directly?"

**What this proves:** Architect-level judgment — turns this chapter's
personal-habit checklist into an enforceable, risk-proportional process
across an organization, not just a single engineer's discipline.

---

### 8. (Architect) A team wants to let non-engineers (support leads, compliance staff) propose prompt wording changes directly, without going through an engineer for every edit. How do you make that safe, given everything this chapter covers?

**Strong answer:** This is exactly what prompt/code separation enables,
if done correctly — a support lead should be able to propose a
reviewable diff to a text file without touching application logic, but
"can propose" must not mean "can ship." Require: the same versioning
discipline (every proposal is a named, diffable revision, never a
direct live edit) regardless of who authors it; composition structure
that makes clear exactly which composed pieces a given proposal touches
and what else is composed alongside them (so a support lead editing
tone can see, structurally, that a disclaimer block is nearby); a
mandatory before/after check and a second-person diff review before
merge, with the reviewer requirement scaled to what the change touches
— an engineer or the original author can review a pure tone tweak to a
disclaimer-free category, but a compliance-designated approver must
review anything touching a disclaimer-bearing composed piece,
regardless of who proposed it; and a staged rollout for every change,
authored by anyone. The goal is widening who can *propose* a change
without widening who can make it reach 100% of traffic unreviewed.

**Red flag:** Either blocks non-engineers from proposing changes at all
(defeating the actual point of separation) or lets a non-engineer's
change ship without the same review and staged-rollout discipline an
engineer's change would get.

**Follow-up:** "What's the specific structural feature from Section 4
(composition) that makes it possible for a non-engineer to see, before
proposing a change, what else their edit is composed alongside?"

**What this proves:** Can reconcile two goals that look like they're in
tension — democratizing who can propose a prompt change and keeping
every change under the same real safeguards — the mark of genuine
architect-level process design rather than picking one goal and
dropping the other.

## Strategy Tips

- Ground every answer in the specific safeguard (versioning,
  composition, before/after testing, diff review, staged rollout), not
  just the name of the discipline — interviewers at every level probe
  past "we version our prompts" to "what would that have actually
  caught in this specific incident."
- For senior/architect questions, always name a concrete mechanism (a
  weakened-guardrail pattern, a specific composed piece, a specific
  reviewer requirement) rather than an abstract claim that "review is
  good practice."
- If you're new to engineering interviews: it's fine to think out loud
  by naming which of the chapter's six ordered steps a question is
  really asking about first, then reasoning from there — that's exactly
  the structure this chapter's own method models.
