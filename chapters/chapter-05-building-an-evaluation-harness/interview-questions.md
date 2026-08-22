# Chapter 5 Interview Questions: Building an Evaluation Harness

Grouped by level — beginner, intermediate, senior, architect. Each includes
a strong answer, a red flag, a follow-up, and what the question actually
proves. This is the plain-text companion to `interview-questions.html`.

---

### 1. (Beginner) Sable Ridge's engineer followed Chapter 3's process correctly — versioned the prompt, diffed it, ran a before/after check on four samples — and still shipped a regression. Was Chapter 3's process wrong?

**Strong answer:** No — the process was followed correctly. The gap
wasn't process, it was coverage: four convenience-sampled claims
happened not to include a multi-vehicle case, the one structural
variant the shorter prompt actually broke. A before/after check on a
handful of examples can never represent a system's full case
distribution, no matter how carefully each example is checked. That's
exactly why an evaluation harness — a curated, larger golden set
covering the real distribution — is a different, additional discipline
from Chapter 3's change-management process, not a replacement for it.

**Red flag:** Blames the engineer for "not checking carefully enough,"
rather than identifying that four samples is structurally too few to
catch a coverage gap regardless of care taken.

**Follow-up:** "What's the minimum change you'd make to Sable Ridge's
before/after check, without building a full harness, to make this
specific regression more likely to be caught?"

**What this proves:** Understands the chapter's core distinction: a
human-scale spot check and an evaluation harness solve different
problems, and passing one doesn't imply the other would also pass.

---

### 2. (Beginner) What is a "golden set," concretely, per this chapter?

**Strong answer:** A curated, labeled set of test cases — ideally
pulled from real production traffic and reviewed by someone who knows
the domain — that covers a system's actual case distribution, including
every failure mode that's ever been found in production. Each case has
a real, reviewed expected output to score against. It's versioned
exactly like a prompt or a schema, so a score comparison across two
prompt versions is only meaningful if both ran against the same golden
set version.

**Red flag:** Describes a golden set as "just some test examples"
without naming curation from real traffic, domain review, distribution
coverage, or versioning.

**Follow-up:** "If you only have synthetic (not real production) data
to start with, what do you do differently to keep the dataset
trustworthy?"

**What this proves:** Knows the specific properties that make a test
set "golden" rather than just "some inputs someone wrote."

---

### 3. (Intermediate) A teammate says: "we score every eval case with an LLM judge, since it's more flexible than exact match." What's the gap in defaulting to that, per this chapter?

**Strong answer:** This chapter's rule of thumb is the opposite default:
score deterministically wherever the case structure allows (exact
match, set comparison, schema validation), and reach for a
non-deterministic, model-based judge only where the structure genuinely
doesn't allow a deterministic check — for example, a fixed-value field
like Sable Ridge's liability determination should be exact-matched, not
judged. Defaulting to an LLM judge everywhere also means taking on judge
calibration (does the judge's score actually agree with a human's) as a
real, separate discipline — Chapter 6's job — rather than getting a
simple, unambiguous answer for free where one is available.

**Red flag:** Treats "LLM judge" as strictly more powerful with no
downside, without naming the calibration burden or the cases where a
deterministic check is both sufficient and strictly more reliable.

**Follow-up:** "Name one field in Sable Ridge's ClaimScribe output that
should never be scored by an LLM judge, and why."

**What this proves:** Understands the deterministic-first scoring rule
as a real engineering default, not a limitation to work around.

---

### 4. (Intermediate) Your team has a fast "smoke test" of 3 canary cases that runs on every commit, plus a slower full eval that runs nightly. A PR passes the smoke test. Is it safe to merge?

**Strong answer:** Not necessarily — a smoke test answers a narrower
question ("did this obviously break something") than a full eval
answers ("is this actually good across the real case distribution").
Sable Ridge's incident is exactly what happens when a small, fast check
is treated as sufficient evidence for a decision that needs the larger
one: the multi-vehicle regression would very plausibly have passed a
3-case smoke test too, if none of the 3 canaries happened to be a
multi-vehicle claim. A PR passing the smoke test is a "not obviously
broken" signal, not an "actually good" signal — the full eval (or at
minimum, its result from a very recent run) is what that requires.

**Red flag:** Treats "passed the smoke test" and "safe to ship" as
equivalent statements.

**Follow-up:** "How would you decide which cases belong in the smoke
test versus only in the full golden set?"

**What this proves:** Understands the smoke-test/real-eval distinction
as a real engineering boundary with real consequences, not a naming
preference.

---

### 5. (Senior) You're designing a golden set for a new system with six months of production traffic to draw from. Walk through how you'd build it.

**Strong answer:** Start from real traffic, not invented examples —
pull real, anonymized inputs from production logs. Have someone who
actually understands the domain review each candidate case and correct
the expected output; unreviewed synthetic or self-labeled items dilute
the trust that makes a golden set actually golden. Deliberately cover
the real case distribution by crossing the outcome categories that
matter with the structural variants that matter (for Sable Ridge:
liability outcome crossed with claim shape), not just sampling randomly
and hoping for coverage. Add a case for every failure mode that's ever
been reported, the day it's found — an easy-cases-only set "scores 95
percent forever and tells you nothing." Version the set from day one so
future prompt comparisons are apples-to-apples.

**Red flag:** Proposes building the set entirely from invented or
synthetic examples, or doesn't mention reviewing/correcting expected
outputs before trusting them.

**Follow-up:** "Six months from now, a new failure mode shows up in
production that your golden set doesn't cover. What's your process for
handling that?"

**What this proves:** Can execute this chapter's golden-set-curation
method end to end, not just recite its properties.

---

### 6. (Senior) Design the eval harness's runner so it can be tested today against a fixture and later against a live model with minimal rework. What's the key design decision?

**Strong answer:** Build the runner around a swappable model interface —
a single function signature (case in, structured prediction out) that
the scoring logic calls without knowing or caring whether the
implementation is a deterministic fixture, a captured transcript
lookup, or a real API call. The golden set, the scoring functions, and
the aggregation/reporting logic should never need to change when the
underlying model_fn changes; only a new implementation of that one
interface is added. This is exactly how this chapter's own project
harness is built — a fixture model by default, with a documented,
currently-disabled live-model function behind the same interface for a
learner whose model endpoint is reachable.

**Red flag:** Couples the scoring logic directly to one specific way of
calling a model, requiring changes to the scorer itself to switch from
a fixture to a live call.

**Follow-up:** "What's one thing that could differ between a fixture's
output and a real model's output that your scoring logic needs to
handle gracefully either way?"

**What this proves:** Can make the harness-design decision that keeps a
harness useful before a live model is available and after, without a
rewrite.

---

### 7. (Architect) You're standardizing evaluation-harness practice across an organization with dozens of LLM-backed features, each currently spot-checked ad hoc the way Sable Ridge's ClaimScribe was. What do you require?

**Strong answer:** Require every feature team to maintain a versioned
golden set curated from that feature's real production traffic, with
domain review on every case and a changelog recording why each case was
added — treating the dataset as a living, owned artifact, not a
one-time export. Require deterministic scoring by default, with any
model-based judge usage justified and calibrated per Chapter 6's
discipline before being trusted for a ship/no-ship decision. Require
every team to distinguish a fast smoke test (canary cases, every
commit) from the full eval (before any change reaches real traffic) and
never treat the former as sufficient for the latter's decision.
Require every eval run's result to be persisted with a version and
timestamp so a regression is discoverable by querying history, not by
a supervisor's hunch three weeks later. This turns "we spot-checked it
and it looked fine" from an accepted answer into a rejected one,
organization-wide.

**Red flag:** Proposes a general encouragement to "write more tests"
without requiring the specific artifacts (versioned golden set, review
process, persisted history) that make evaluation actually repeatable
and auditable.

**Follow-up:** "How would a persisted eval-history requirement have
specifically shortened Sable Ridge's three-week detection gap?"

**What this proves:** Architect-level judgment — converts a
single-engineer discipline into organization-wide required
infrastructure with real artifacts, not just a shared value statement.

---

### 8. (Architect) A team argues building and maintaining a golden set is too expensive for a feature that changes rarely — "we'll just add a real eval once it's more mature." What's the risk in that reasoning, and how would you respond?

**Strong answer:** The risk is exactly Sable Ridge's incident shape: a
"mature," rarely-changed feature is precisely where a spot-check-based
process quietly earns trust it hasn't verified, so when a change
finally does happen, there's no real measurement infrastructure and no
historical baseline to compare against — the team is starting from
zero at the worst possible time. The response isn't "build the full
handbook-grade platform on day one" — Section 4's own guidance supports
starting small (a dozen to twenty well-chosen cases, covering the real
outcome/shape distribution, is far more valuable than zero); it's that
"rarely changes" is a reason to start the golden set now, cheaply, while
the system's current behavior can still be captured and labeled as the
baseline, not a reason to defer it until a change is already being
planned and the historical comparison point no longer exists.

**Red flag:** Accepts "it's mature, so it's low-risk" as sufficient
justification to defer building any measurement infrastructure at all.

**Follow-up:** "What's the smallest golden set you'd consider worth
building today, for a feature that changes twice a year?"

**What this proves:** Can push back on a plausible-sounding
cost-deferral argument with the actual mechanism (losing the baseline,
not just "eventually needing tests") rather than a generic "testing is
good practice" response.

---

## Strategy Tips

- Ground every answer in the specific mechanism this chapter teaches
  (coverage over convenience-sampling, deterministic-first scoring,
  smoke-test-versus-real-eval, swappable model interface, persisted
  history), not just the phrase "we have an eval set" — interviewers at
  every level probe past that phrase to "what would that eval set have
  actually caught in this specific incident."
- For senior/architect questions, always name a concrete design
  decision (a specific interface, a specific persistence format, a
  specific coverage axis) rather than an abstract claim that
  "evaluation is important."
- If you're new to engineering interviews: it's fine to think out loud
  by naming which of this chapter's six method steps a question is
  really asking about first, then reasoning from there — that's exactly
  the structure this chapter's own method models.
