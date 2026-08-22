# Chapter 12 Interview Questions: Observability for LLM Systems

Grouped by level — beginner, intermediate, senior, architect. Each includes
a strong answer, a red flag, a follow-up, and what the question actually
proves. This is the plain-text companion to `interview-questions.html`.

---

### 1. (Beginner) Thorncastle's TicketFlow logged a flat text line like `"reply drafted, 1.2s"` per request. What's missing from that as a log entry?

**Strong answer:** It has no defined schema — no field a script can
group by, filter on, or compare across requests. A useful structured log
entry for an LLM call needs, at minimum, the prompt version, the model
version, the latency, the cost, the status, a bounded excerpt of the
actual output, and a request ID tying it to every other step of the same
request. TicketFlow's line has none of that — during the real incident,
engineers couldn't even tell which prompt version was live when, because
nothing recorded it.

**Red flag:** Says "just log more stuff" without naming specific,
concrete fields, or claims any JSON output is automatically "structured"
regardless of whether it holds a consistent schema.

**Follow-up:** "Why include the output itself, or an excerpt of it, and
not just a success/failure flag?"

**What this proves:** Understands the concrete difference between a log
line and a structured log entry, not just the word "logging" in the
abstract.

---

### 2. (Beginner) What's the difference between a log and a trace?

**Strong answer:** A log entry describes one event — one LLM call
finishing, with its own metadata. A trace connects multiple related
events (spans) that together make up one request's full path through a
system, especially a multi-step pipeline. A single log entry can tell
you what one step did; only a trace, built from spans sharing a request
ID, can tell you how the steps relate to each other and where time or
failure happened across the whole pipeline.

**Red flag:** Uses "logging" and "tracing" interchangeably, or describes
a trace as just "a bigger log file."

**Follow-up:** "If every step already logs its own latency separately,
what does a trace add that those three separate numbers don't already
give you?"

**What this proves:** Has the basic vocabulary this chapter's tracing
section depends on.

---

### 3. (Intermediate) A pipeline's end-to-end latency is measured at 14.2 seconds. What can and can't you conclude from that single number alone?

**Strong answer:** You can conclude the full request took 14.2 seconds
combined. You cannot conclude which step caused most of that time — in
TicketFlow's own real, live-measured 3-step pipeline, one step
(`draft_reply`) accounted for 55% of the total time, more than the other
two steps combined, and that's invisible in the single aggregate number.
A trace with per-step spans is what turns "the pipeline is slow" into
"this specific step is slow," which is the only version of that finding
an engineer can actually act on.

**Red flag:** Treats a single end-to-end latency number as sufficient
for diagnosing a slow pipeline, without naming that it hides per-step
detail.

**Follow-up:** "How would you decide whether a slow step is slow because
of the model call itself, or because of non-LLM work like a database
lookup?"

**What this proves:** Understands why a single aggregate metric is
insufficient for a multi-step system, and why per-step tracing is the
fix.

---

### 4. (Intermediate) Design a structured log schema for an LLM call in a production support-ticket system. What fields do you require, and why each one?

**Strong answer:** Request ID (to correlate this call with every other
step of the same request), timestamp, prompt version (to know exactly
which prompt template produced this output), model version (since model
behavior changes across versions), latency, cost, status, and a bounded
excerpt of the actual output (not the full text on every call, but
enough to recognize what happened during an incident without needing to
reproduce the call). Each field answers a specific question an incident
investigation will actually ask.

**Red flag:** Lists generic fields ("logs," "metrics," "some metadata")
without connecting each one to a specific question it answers during a
real incident.

**Follow-up:** "Why truncate the output to an excerpt instead of logging
it in full every time?"

**What this proves:** Can turn "we should log stuff" into an actual,
justified, minimal-but-sufficient schema.

---

### 5. (Senior) Design the observability layer for a new three-step LLM pipeline (extract, enrich, generate) going into production for the first time.

**Strong answer:** Structured logs on every step with a shared schema
(prompt version, model version, latency, cost, status, bounded output
excerpt), all correlated by one request ID generated at pipeline entry
and passed through every step. Distributed tracing recording each step
as its own span under one parent trace, so per-step timing and failure
localization are available without manual reconstruction. At least one
predictive monitor built on a real trend — not just a point-in-time
threshold — on the signal that actually reflects this pipeline's real
failure modes (which may not be a simple error rate, if a step can
return a technically-valid-but-degraded result the way TicketFlow's
account-context step did). All three pieces working together, not any
one alone.

**Red flag:** Proposes only logging, or only a dashboard, without
naming distributed tracing and a trend-based predictive check as
separate, necessary pieces.

**Follow-up:** "How would you decide what 'good' output looks like for
this pipeline's monitor, if a technically-valid response can still be a
real failure?"

**What this proves:** Can design a complete observability layer instead
of reaching for one piece (usually just logging) as if it solved the
whole problem alone.

---

### 6. (Senior) A live 3-step pipeline trace showed one step's latency at 7832.5ms out of a 14228.4ms total, with the sum of all three spans exactly matching the total pipeline time. What does the exact match tell you, and what would a mismatch have told you?

**Strong answer:** An exact match between the sum of spans and the total
pipeline duration confirms the pipeline is genuinely sequential with no
gaps — each step starts right when the previous one ends, with no idle
time or unaccounted work in between. A mismatch (total pipeline time
greater than the sum of spans) would indicate unaccounted-for time
somewhere — queueing, a step that wasn't instrumented, or overhead
between steps that the trace isn't currently capturing — a real, catchable
gap in the trace's own coverage, not just measurement noise.

**Red flag:** Doesn't recognize that the two numbers should match for a
genuinely sequential pipeline, or can't explain what a mismatch would
imply about the trace's own completeness.

**Follow-up:** "How would you extend this trace to also catch idle time
spent waiting in a queue before a step starts running?"

**What this proves:** Reasons precisely about what a trace's own
internal arithmetic implies, not just reading off the biggest number.

---

### 7. (Architect) You're setting observability standards across an organization running dozens of LLM-powered pipelines. What do you require?

**Strong answer:** Require a real, defined logging schema for every LLM
call across every pipeline (prompt version, model version, latency,
cost, status, bounded output, request ID) — no team shipping with flat,
unstructured log lines. Require every multi-step pipeline to propagate
one shared request ID through all of its steps and emit real trace spans,
so any incident can be localized to a specific step without manual log
correlation. Require every pipeline to have at least one monitor built on
a real trend in a signal that reflects that pipeline's actual failure
modes, not just a generic error-rate threshold copied from another team's
dashboard — and require an explicit statement, per pipeline, of what a
"technically successful but actually bad" output looks like for that
specific system, since that's exactly the failure shape a generic
success/failure flag misses.

**Red flag:** Proposes a single blanket logging/monitoring template for
every pipeline without requiring teams to think about what their own
system's real failure modes actually are.

**Follow-up:** "How would you audit, org-wide, whether a team's 'error
rate' metric is actually catching the failures that matter for their
specific pipeline?"

**What this proves:** Architect-level judgment — converts ad hoc
per-team logging into a governed, correlated, trend-aware observability
practice that scales across many different pipeline shapes.

---

### 8. (Architect) A team proposes lowering their alert threshold from a 5% error rate to a 2% error rate, arguing this will let them catch problems earlier. Evaluate that plan.

**Strong answer:** Lowering a threshold doesn't add prediction — it just
moves the same reactive trigger point to a smaller number, and produces
more false alarms on ordinary noise along the way. It still only fires
after the (lower) ceiling has already been crossed. A genuinely earlier
warning needs a trend-based check — is the error rate (or whatever
signal matters) rising in a way that will cross a ceiling soon if
unchanged — which answers a different question than any single
threshold, however low, can answer. The right response is proposing a
trend check alongside the existing threshold (kept as a real backstop
for fast spikes a trend check might not catch in time), not treating a
lower number as a substitute for one.

**Red flag:** Agrees that a lower threshold alone solves "catching
problems earlier" without naming that it's still fundamentally reactive.

**Follow-up:** "What real production data would you need to set a
reasonable rising-trend threshold for a specific pipeline?"

**What this proves:** Distinguishes reactive threshold-tuning from
genuinely predictive monitoring at the organizational-policy level, not
just within one project's code.

---

## Strategy Tips

- Ground every answer in a specific mechanism this chapter teaches (a
  structured log's real schema, a trace's per-step spans and their
  internal ordering checks, a trend-based predictive monitor versus a
  reactive threshold), not just the phrase "add observability" —
  interviewers probe past that phrase to "which specific failure mode
  does this technique catch, and how?"
- For senior/architect questions, always name a concrete mechanism (why
  a trace's span sums should match its total duration, why a lower
  threshold isn't the same as a predictive check, why "success" and
  "good" are separate questions) rather than an abstract claim that
  "systems should be observable."
- If you're new to engineering interviews: it's fine to think out loud by
  naming which of this chapter's three disciplines (structured logging,
  distributed tracing, predictive monitoring) a question is really about
  first, then reasoning from there — most observability questions map
  cleanly onto one or a combination of the three.
