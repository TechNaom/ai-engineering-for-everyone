# Emberlyn Regional Transit Authority — Production LLM System Design Document

**SOLUTION** — one complete, valid reference response. Not the only
correct response (the prose sections are intentionally open-ended), but
every objectively-checkable fact (the profile facts and the depths they
imply) is correct, and every prose section names a real, specific
mechanism rather than a generic restatement of the section title. See
`../RUBRIC.md` for how this was graded.

---

## Component 1: CommuteNote

### 1.1 Job-to-be-done

A rider, mid-trip or about to start one, wants a real, current answer to
"how do I get from A to B right now, and is anything disrupting my
route" — asked through the transit app used by tens of thousands of
riders across the region every day.

### 1.2 Request path

Synchronous with streaming. A rider is actively looking at their phone
waiting for an answer before deciding whether to leave now, wait, or
take a different route — the same real-time, actively-watched request
path Chapter 2's own method calls out as the first thing that has to be
decided correctly, because every later layer inherits the mistake if
this is wrong.

### 1.3 Deterministic vs. nondeterministic split

Real-time vehicle location, scheduled arrival times, and active
service-disruption alerts are all pulled from Emberlyn's existing
dispatch and scheduling systems of record as deterministic tool calls —
none of that is left to the model to "remember" or guess. The model's
only job is genuine synthesis: turning a rider's plain-language question
plus the deterministic data just retrieved into one clear, correctly-
prioritized natural-language answer (e.g., correctly leading with the
disruption that actually affects this rider's specific route, not a
generic list of every disruption system-wide).

### 1.4 Architecture decision

Plain prompt with tool calling. CommuteNote needs live, structured,
frequently-changing operational data (vehicle positions, disruption
status) — RAG's citation-over-static-text strength doesn't fit real-time
operational state, and there's no stable-format or cost/latency need
here that fine-tuning would solve better than a well-designed tool-
calling prompt. The task's shape (look up current data, then answer) does
not need unknown-length, model-directed multi-step reasoning, so a full
agentic architecture would be added complexity with no matching need per
Chapter 2's own default-to-plain-prompt-first guidance.

### 1.5 System profile

```python
profile = {
    "user_facing": True,
    "traffic": "high",
    "real_time": True,
    "reversibility": "slow",
    "multi_step": True,
}
```

*(`multi_step`: a real CommuteNote answer chains a disruption/vehicle-
location lookup step into a rider-facing answer-drafting step.
`reversibility`: a rider who is told the wrong thing about a disruption
has already acted on it by the time it's corrected — left early, missed
a connection, made a real decision based on false information — which is
not something a corrected message after the fact undoes.)*

### 1.6 Composition depths

```python
depths = {
    "evaluation": "full",
    "cost_engineering": "full",
    "latency_engineering": "full",
    "reliability_engineering": "full",
    "deployment_pattern": "full",
    "observability": "full",
}
```

Every row lands "full" — not because "customer-facing systems always
need everything," but because CommuteNote's own specific facts
independently trigger every row: `user_facing` alone is enough to push
evaluation, and combined with `real_time` it pushes both latency and
reliability engineering; `traffic="high"` alone pushes cost engineering,
and combined with `user_facing` pushes the deployment-pattern row too;
`multi_step`, `traffic`, and `user_facing` each independently would have
been enough on their own to push observability to "full." This is a
genuinely maximal case, not a rubber-stamped one.

### 1.7 Evaluation plan (Chapter 5)

A real golden set curated from real rider questions and real disruption
scenarios, crossing the outcomes that matter (normal service, minor
delay, major disruption, service suspended, invalid/unanswerable
question) with the input shapes that matter (a specific route named, a
general area named, a specific vehicle/line named). Scored
deterministically wherever possible — does the answer name the correct,
current disruption status for the rider's actual route, does it cite a
correctly-retrieved arrival time — reaching for Chapter 6's LLM-as-judge
only for the genuinely open-ended "is this phrased clearly for a rider
who's in a hurry" dimension a rules check can't cover. A fast smoke test
(a handful of canary cases covering the five outcome categories) runs on
every prompt change; the full golden set runs before anything ships.

### 1.8 Cost engineering plan (Chapter 8)

The shared system-prompt prefix (schema reference, formatting rules,
Emberlyn's route-naming conventions) is cached exactly, since it repeats
on every single call. Given real, high daily volume, tasks are classified
by whether they genuinely need the more expensive model — a simple
"where's my bus" lookup with no active disruption is a candidate for a
cheaper, faster model; a multi-route disruption-explanation answer stays
on the stronger model — calibrated against real labeled examples, not a
hand-written rule list, per Chapter 8's own calibration discipline.
Per-request cost is measured continuously, not just once at launch, and
a meaningful per-request cost increase is treated as a real regression
worth flagging before it ships, the same baseline-comparison discipline
Chapter 7 taught for quality.

### 1.9 Latency engineering plan (Chapter 9)

Time-to-first-token and time-to-last-token are measured separately.
Since the actual complaint this system has to avoid is "the app feels
like it's hanging" while a rider is actively deciding what to do,
responses stream — a rider sees the disruption lookup's real result
appear as soon as it's ready rather than waiting for the entire drafted
answer to finish generating. The two real steps (lookup, then draft) have
a genuine data dependency (drafting needs the lookup's real output), so
they cannot be parallelized away; what's independently parallelizable is
concurrent requests across different riders, which is a backend-capacity
question, not a per-request restructuring one.

### 1.10 Reliability engineering plan (Chapter 10)

The vehicle-location/disruption-lookup tool call is classified as
retryable (a transient timeout or 5xx is worth a second attempt with
exponential backoff and jitter); a malformed rider question is not
retried, since it will fail identically every time and should surface a
clarifying prompt back to the rider immediately instead. A real retry
limit exists with a labeled fallback: if the live disruption feed itself
is down, CommuteNote says so honestly ("live disruption data is
temporarily unavailable, showing scheduled times only") rather than
silently presenting stale data as current. A circuit breaker tracks
failures across calls to the disruption feed specifically, so a real
feed outage doesn't get hammered by tens of thousands of independent
riders' requests all retrying into the same ongoing incident at once.

### 1.11 Deployment plan (Chapter 11)

Every prompt or routing change is shadowed against real traffic first
(output discarded, compared, zero real rider impact), then canaried to a
small, real slice with a stated decision rule: a real minimum sample
size, a real error-rate ceiling relative to baseline, and a real
latency-regression ceiling relative to baseline, each with a named
promote/hold/rollback outcome — never "watch and see." The rollback
trigger (an error-rate multiple or an explicit manual override) is
defined in advance. Config (routing weights, prompt template text) is
kept separate from code (new dispatch logic, new tool schemas), so a
config-shaped emergency rollback can happen in the time it takes to flip
a value, not a full review-and-deploy cycle.

### 1.12 Observability plan (Chapter 12)

Every call is logged with the full required schema (prompt version,
model version, latency, cost, status, a bounded output excerpt, and a
shared request ID). The lookup-then-draft pipeline is traced end to end
under one request ID, so a degraded answer can be localized to the
lookup step or the drafting step specifically, not just flagged as "the
pipeline was slow" in aggregate. At least one predictive monitor tracks a
trend in rider-reported "this was wrong" flags per route, not just an
aggregate error rate — the same TicketFlow-shaped gap Chapter 12's own
lesson demonstrated a flat aggregate rate can hide.

---

## Component 2: MaintainNote

### 2.1 Job-to-be-done

A maintenance engineer, after finishing a vehicle inspection or repair,
wants their raw handwritten or dictated field notes turned into a
structured, compliance-ready maintenance-report entry — filed into
Emberlyn's regulatory maintenance record, reviewed by the engineer before
it's finalized.

### 2.2 Request path

Asynchronous. No rider or dispatcher is watching a screen wait on this —
an engineer submits field notes at the end of a shift, and the drafted
report entry is ready for their review whenever they next check, not
synchronously blocking anything.

### 2.3 Deterministic vs. nondeterministic split

The vehicle ID, inspection date, and required regulatory-field checklist
(which fields a compliance filing must include) are all deterministic
lookups against Emberlyn's existing fleet-maintenance system of record.
The model's job is synthesis: turning an engineer's own free-text notes
into the structured, correctly-categorized report language the
regulatory filing format requires.

### 2.4 Architecture decision

Plain prompt with tool calling, using structured output (Chapter 4's
contract discipline) for the report's own required fields. No RAG (the
regulatory checklist is a small, stable set of fields pulled directly via
tool call, not a large changing corpus needing citation), no fine-tuning
(the format is stable enough that a well-versioned prompt plus a strict
output schema covers it, with no demonstrated cost/latency need
prompting can't hit), no agentic multi-step reasoning (this is a
single, bounded transformation task, not open-ended tool use).

### 2.5 System profile

```python
profile = {
    "user_facing": False,
    "traffic": "low",
    "real_time": False,
    "reversibility": "slow",
    "multi_step": True,
}
```

*(`user_facing`: only Emberlyn's own maintenance engineers ever see this
— no external rider or customer. `traffic`: Emberlyn's maintenance team
files on the order of dozens of reports a week, not thousands a day.
`multi_step`: a real MaintainNote entry chains an issue-extraction step
(pulling the real, specific problems out of an engineer's free-text
notes) into a compliance-formatting step (mapping those issues onto the
regulatory filing's required structure). `reversibility`: this is the
one fact worth real attention — even though an engineer reviews the
draft before filing, a maintenance record that's actually incorrect
**after** filing becomes part of a real regulatory compliance record,
which is genuinely hard to quietly correct after the fact, unlike a
same-session dispatcher re-ask. The human review step makes a bad
*draft* cheap to catch; it does not make a bad *filed* record cheap to
undo, which is the fact this profile is actually about.)*

### 2.6 Composition depths

```python
depths = {
    "evaluation": "full",
    "cost_engineering": "light",
    "latency_engineering": "light",
    "reliability_engineering": "light",
    "deployment_pattern": "light",
    "observability": "full",
}
```

A genuinely mixed result, not a rubber-stamped "internal tool, everything
light" — the same trap the lesson's own third worked example warned
against. `multi_step` alone is enough to push both evaluation and
observability to "full," independent of the four "light" rows sitting
right next to them. Cost, latency, reliability, and deployment all land
"light" because MaintainNote genuinely has low traffic, no synchronous
live user waiting, and no direct external exposure — but that's four
separate, individually-justified decisions, not a consequence of the two
"full" rows, and not a consequence of "it's internal" as a label.

### 2.7 Evaluation plan (Chapter 5)

Full golden-set discipline, not just a smoke test — driven by
`multi_step`, not by traffic or user exposure. A real golden set of past
engineer field notes (anonymized) crossed against the compliance
checklist's own required-field categories, checking that every regulated
field required by the filing format is actually populated and correctly
categorized from the source notes. This matters specifically because a
report that's well-formed but has silently mis-categorized or dropped an
issue is exactly the technically-succeeded-but-actually-wrong shape
Chapter 12's own lesson warned a flat status flag can't catch — and
here, an incorrect filed record is the "slow to reverse" consequence
this profile is built around.

### 2.8 Cost engineering plan (Chapter 8)

Deliberately light. At dozens of calls a week, there is no real caching
or model-routing win to chase — the whole month's spend at this volume
is negligible regardless of which model answers. Effort here would be
wasted engineering time, not extra safety, per this chapter's own rule
that cost-engineering depth tracks traffic on its own.

### 2.9 Latency engineering plan (Chapter 9)

Deliberately light. No rider or dispatcher is watching a screen wait on
this — an engineer checks their filed draft whenever they next open the
tool, not synchronously. Streaming or parallelism work here would solve
a problem nobody actually has.

### 2.10 Reliability engineering plan (Chapter 10)

Light, but not zero: a basic retry-with-backoff on a failed model call is
still cheap and worth having (Chapter 10's cheapest control). No full
circuit breaker or dedicated fallback model — an occasional failure just
means the engineer's draft isn't ready yet, with no live customer
exposed to the wait, which is the specific condition this chapter's
reliability-engineering row actually checks for.

### 2.11 Deployment plan (Chapter 11)

Light: a staged rollout to one maintenance depot before the rest of the
fleet's engineering teams, with a manual go/no-go review after a week —
not the full shadow-then-canary-with-a-stated-sample-size machinery,
which a system this low-traffic would sit in Chapter 11's own "not
enough data yet" state for weeks regardless. Config (the compliance
checklist mapping) is still kept separate from code, since that
separation is cheap and worth keeping regardless of scale.

### 2.12 Observability plan (Chapter 12)

Full, driven by `multi_step` alone, independent of the four "light" rows.
Structured logging on both the issue-extraction and compliance-formatting
steps, correlated by a shared request ID, plus real per-step tracing —
so if a filed report is later found to be wrong, an investigator can
determine whether the extraction step missed a real issue in the source
notes or the formatting step mis-categorized an issue it correctly
extracted, rather than needing to manually reconstruct which of the two
steps actually failed. A predictive monitor is not the priority here (low
volume means a meaningful trend is hard to establish statistically) — the
structured logs and traces themselves are the load-bearing piece for this
component, which is a legitimate, honest reason "full" observability
doesn't automatically mean "identical instrumentation" to CommuteNote's.

---

## Part 3: Cross-component synthesis

### 3.1 Why these two components land on different depths

CommuteNote lands "full" on every row because its own specific facts each
independently trigger it: real customer exposure, real high traffic, a
real synchronous wait, a real hard-to-reverse consequence, and a real
chained pipeline, all at once. MaintainNote lands "full" only on
evaluation and observability, both driven by the same single fact
(`multi_step`) — its other four rows land "light" because it genuinely
lacks the traffic, the real-time exposure, and the direct customer
contact that drive those specific rows, independent of being internal or
low-traffic in general. The actual divergence is not "customer-facing
versus internal" as a label — it's that CommuteNote's five profile facts
each happen to be the "expensive" value, and MaintainNote's happen to be
a genuine mix, with `multi_step` and `reversibility="slow"` being the two
facts that keep it from being an all-"light" system the way a truly
low-stakes internal tool (like the lesson's own QueueNote) would be.

### 3.2 What would change each component's profile

**CommuteNote:** if Emberlyn later added a fully separate, low-traffic
internal ops dashboard reusing the same underlying disruption data but
shown only to dispatchers (not riders), that specific feature's own
profile would flip `user_facing` to false and likely `traffic` to "low,"
pulling several of its rows toward "light" — a genuinely different
composition decision from CommuteNote's own rider-facing surface, even
though both consume the same underlying data. **MaintainNote:** if
Emberlyn later auto-filed a maintenance report without engineer review
for routine, low-severity issues below a defined threshold (to reduce
engineer workload), `reversibility` for that auto-filed path would need
re-examination — the review step that currently exists is exactly what
keeps a bad *draft* cheap, and removing it for even a subset of reports
would be a real profile change requiring the whole composition pass to
be re-run for that specific path, not grandfathered in under the
existing manually-reviewed profile.

### 3.3 Shared infrastructure risk

Both components are built and operated by the same small Emberlyn
platform team, and both plausibly share the same underlying model
provider account, prompt-versioning tooling, and deployment pipeline. The
real risk: a change made for MaintainNote's sake — for example, rotating
to a cheaper model to save cost on its low-value traffic, a perfectly
reasonable Chapter 8 decision for MaintainNote's own "light" cost row —
could get applied through shared tooling to CommuteNote as well if the
two aren't cleanly separated at the deployment-config level, silently
degrading a "full"-tier, safety-adjacent, customer-facing system for a
savings that only made sense for the "light"-tier one. The guard against
this is the same config/code separation Chapter 11's own method names as
non-negotiable: each component's model routing, prompt versions, and
deployment config must be independently addressable and independently
deployable, never bundled into one shared config file "since they're
both LLM features anyway" — the exact shortcut that would silently
reintroduce the risk this whole document's differential composition work
was built to avoid.
