# Chapter 9 Interview Questions: Latency Engineering: Streaming, Batching, and Parallelism

Grouped by level — beginner, intermediate, senior, architect. Each includes
a strong answer, a red flag, a follow-up, and what the question actually
proves. This is the plain-text companion to `interview-questions.html`.

---

### 1. (Beginner) TriagePath's team added more server workers to fix a "slow" complaint, and the wait barely changed. What did they misdiagnose?

**Strong answer:** They treated "slow" as one problem when it was really
about a single patient's own request going through three sequential
steps — extract symptoms, then classify urgency from those symptoms, then
draft a summary from both. More workers let the system handle more
*different* patients at the same time, which is real, but it does
nothing for how long any *one* patient's own dependent chain of steps
takes to run in order. The fix needed to target the actual bottleneck
(a sequential chain, plus no streaming), not just add more concurrency
and hope.

**Red flag:** Assumes "add more compute/workers" is a general-purpose fix
for any kind of slowness, without asking whether the wait is actually
inside one request's own dependent steps.

**Follow-up:** "What's the difference between what more workers helped
with here and what nurses were actually complaining about?"

**What this proves:** Understands that concurrency helps independent
work, not one request's own internal sequence.

---

### 2. (Beginner) What's the difference between time-to-first-token and time-to-last-token?

**Strong answer:** Time-to-first-token is how long a user waits before
anything appears at all. Time-to-last-token is how long the entire
response takes to finish generating, start to finish. They're genuinely
different numbers — a fix can improve one and leave the other completely
unchanged, which is exactly what streaming does: it improves
time-to-first-token without touching time-to-last-token at all.

**Red flag:** Treats "latency" as one single number instead of naming
these as two distinct, separately measurable things.

**Follow-up:** "If a user says a feature 'feels slow' but the total
response time hasn't changed, which of the two numbers would you check
first?"

**What this proves:** Has the basic vocabulary this whole chapter depends
on, not just a vague sense that "faster is better."

---

### 3. (Intermediate) Does streaming make a response finish generating faster?

**Strong answer:** No. Streaming changes when the user starts *seeing*
output — it moves the first visible content much earlier — but it does
not reduce the total amount of work the model has to do, the total
number of tokens it has to generate, or how fast the underlying hardware
generates them. A measured example: a short response's time-to-first-
token and time-to-last-token were close together (under a second each),
but a longer response's time-to-first-token stayed about the same while
its time-to-last-token stretched to over 20 seconds — streaming would
make the user see the first word of that long response quickly, but the
whole thing still takes just as long to finish.

**Red flag:** Claims streaming "speeds up" the model or reduces total
generation time — a common but incorrect assumption.

**Follow-up:** "If total completion time is genuinely too slow, what
would you actually change, since streaming won't fix it?"

**What this proves:** Understands streaming's real mechanism (visibility,
not speed) rather than treating it as a generic performance fix.

---

### 4. (Intermediate) A team wants to batch requests to a live, interactive chat feature to save cost. What real trade-off are they accepting?

**Strong answer:** Grouping requests into a batch can improve aggregate
throughput, but an individual request grouped into that batch can wait
longer than it would have running alone — the two move in opposite
directions once a batch grows large enough. For a genuinely offline job
with no deadline, that trade is fine; "queuing is an asset, not a
failure" when the metric that matters is total job completion time. For
a live user waiting on one answer, the metric that matters is that one
request's own time-to-first-token and time-to-last-token, and batching
directly works against both.

**Red flag:** Describes batching as a pure win ("more efficient, so
apply it everywhere") without naming the individual-wait cost it
introduces.

**Follow-up:** "Is there a batch size or timing window where this
trade-off would actually be acceptable for a live feature?"

**What this proves:** Understands batching as a real trade, not a free
throughput upgrade, and can reason about when the trade is worth
making.

---

### 5. (Senior) Design a latency-engineering plan for a three-step pipeline (retrieve context, then reason over it, then draft a final answer) where users report it "feels slow."

**Strong answer:** Start by measuring time-to-first-token and time-to-
last-token separately from real requests, not guessing from the
complaint. Map the pipeline's actual dependencies: does step 2 need step
1's real output, and does step 3 need both? If yes — which is the normal
shape for retrieve-then-reason-then-draft — parallelism cannot shorten
that chain no matter how much concurrency is added; that lever only
applies across different users' independent requests, not within one
user's own sequential steps. If the complaint is really about perceived
responsiveness and time-to-first-token is the actual gap, stream the
final drafting step's output so the user sees something well under a
second in, even though the true end-to-end time hasn't changed. If the
complaint is genuinely about total completion time, the only real levers
left are reducing what each step actually has to do or using a faster
model for a step, since the chain itself can't be reordered or
parallelized away.

**Red flag:** Proposes "add parallelism" as the first fix without first
checking whether the three steps are actually independent.

**Follow-up:** "How would you decide whether it's worth restructuring the
pipeline so retrieval and some reasoning could happen in parallel,
versus accepting the sequential shape?"

**What this proves:** Can correctly diagnose which lever applies to a
real dependency-constrained pipeline instead of reaching for a default
"more concurrency" fix.

---

### 6. (Senior) A benchmark shows a live model's time-to-first-token staying flat around one second across very different prompt lengths, while time-to-last-token scales directly with how much the model has to generate. What does that pattern tell you, and what wouldn't it tell you?

**Strong answer:** It tells you the model reaches its first generated
token in roughly constant time regardless of how long the eventual
response will be — expected, since the model doesn't know how long its
own answer will be until it's generating it, and the first token doesn't
depend on the rest. It tells you streaming will feel equally responsive
regardless of expected response length, which is a real, useful fact for
deciding where to invest in streaming. What it does *not* tell you is
anything about whether the backend has spare capacity under concurrent
load — a single-request benchmark like this doesn't reveal how either
number changes once many users hit the system at once, which needs a
separate, real concurrent-load measurement, not an extrapolation from
one request at a time.

**Red flag:** Assumes a single-request latency benchmark predicts
production behavior under real concurrent load without qualification.

**Follow-up:** "How would you design a test to find out what happens to
both numbers under real concurrent load?"

**What this proves:** Reads a real benchmark for what it actually shows
and stops at the edge of what it doesn't, instead of over-generalizing
from a clean single-request measurement.

---

### 7. (Architect) You're setting latency-engineering standards across an organization running dozens of LLM-powered features, from live chat to overnight batch reporting. What do you require?

**Strong answer:** Require every feature to measure time-to-first-token
and time-to-last-token separately, from real requests, before any
latency work starts — not a single combined "latency" number, and not a
guess from user complaints. Require any multi-step pipeline to have its
real data dependencies mapped and documented before anyone proposes
parallelizing it, so engineering time doesn't go toward a lever that
structurally cannot help. Require streaming by default for any live,
interactive feature where perceived responsiveness matters, while being
explicit internally that it doesn't change total completion time.
Require asynchronous batch APIs to be used only for genuinely deadline-
tolerant, offline work, never for anything a live user is waiting on.
Require a latency regression check — comparing a change's measured TTFT
and TTLT against the prior known-good baseline — the same baseline-
comparison discipline this course's regression-testing chapter
established for quality and its cost-engineering chapter suggested for
spend, applied here to time.

**Red flag:** Proposes a single blanket policy ("stream everything" or
"parallelize everything") instead of requiring per-feature measurement
and dependency mapping.

**Follow-up:** "How would you audit, org-wide, whether a team's claimed
latency fix actually moved the number it was supposed to move?"

**What this proves:** Architect-level judgment — converts ad hoc latency
tuning into a governed, measured practice that correctly separates TTFT
from TTLT across very different feature types.

---

### 8. (Architect) A team proposes parallelizing a five-step agent pipeline by "just adding more workers" to cut latency, without describing the steps' actual dependencies. How do you respond?

**Strong answer:** Push back on the proposal until the pipeline's real
data dependencies are mapped, step by step — which steps genuinely don't
need each other's output, and which do. Parallelism is safe and often a
real win exactly where operations are truly independent: no shared state,
no ordering requirement, no step whose input is another step's output.
Where a step's input *is* a prior step's output — the common shape for a
reasoning pipeline that plans, then acts, then reflects on the result —
adding workers changes nothing about that one request's own wall-clock
time, because the chain still has to run in order; it only helps if the
system is also serving many other requests concurrently. The right
response isn't "parallelism is bad" or "add the workers and see" — it's
"show me the dependency graph first, then we'll know which steps, if
any, are actually parallelizable, and budget the engineering effort
accordingly instead of guessing."

**Red flag:** Either approves adding workers without asking about
dependencies, or rejects parallelism for the whole pipeline
indiscriminately without checking whether some steps genuinely are
independent.

**Follow-up:** "If two of the five steps turned out to be genuinely
independent, how would you restructure the pipeline to actually realize
that win?"

**What this proves:** Applies dependency-mapping judgment at the level of
individual pipeline steps, not a blanket policy for the whole system.

---

## Strategy Tips

- Ground every answer in a specific mechanism this chapter teaches
  (TTFT versus TTLT, the throughput-versus-individual-wait trade-off in
  batching, real data dependencies capping parallelism), not just the
  phrase "make it faster" — interviewers probe past that phrase to
  "which number moved, and why?"
- For senior/architect questions, always name a concrete, measured
  distinction (a real benchmark's TTFT-flat-but-TTLT-scaling pattern, a
  pipeline's actual dependency graph) rather than an abstract claim that
  "performance matters."
- If you're new to engineering interviews: it's fine to think out loud by
  naming which of this chapter's three levers (streaming, batching,
  parallelism) a question is really asking about first, then reasoning
  from there.
