# Chapter 2 Interview Questions: System Design for LLM-Powered Features

Grouped by level — beginner, intermediate, senior, architect. Each includes
a strong answer, a red flag, a follow-up, and what the question actually
proves. This is the plain-text companion to `interview-questions.html`.

---

### 1. (Beginner) Why would you choose a streaming response over a normal synchronous one for a customer-facing chat feature?

**Strong answer:** Streaming sends tokens to the client as they're
generated instead of making the user wait for the entire response, which
improves *perceived* latency — specifically time-to-first-token — even
if the total time to finish generating is unchanged. For a feature where
a human is actively watching a screen (like PortfolioPilot's in-app
Q&A), a first partial sentence arriving quickly feels responsive, while
a multi-second blank spinner feels broken, even at the same total
completion time.

**Red flag:** Says streaming "makes the model faster," confusing
perceived latency (time-to-first-token) with actual total generation
time — streaming doesn't change how long the model takes to finish, it
changes when the user starts seeing output.

**Follow-up:** "Name one real cost streaming adds, beyond implementation
complexity."

**What this proves:** Understands the specific mechanism behind
streaming's benefit, not just that "streaming is good UX."

---

### 2. (Beginner) In the lesson's hook, PortfolioPilot's model gave a customer a wrong year-to-date return figure. Was that a model bug?

**Strong answer:** No — it was a design bug. The model was asked to
compute the return itself from raw numbers in its context instead of
calling a deterministic calculation service and reporting its result.
Any subtask with exactly one correct, computable answer should be
pushed into deterministic code (a tool call), leaving the model to
handle only genuine synthesis and language understanding. The fix isn't
a better model or a better prompt — it's moving the calculation out of
the model's job entirely.

**Red flag:** Suggests the fix is "use a smarter model" or "tell it to
double-check its math," rather than removing the arithmetic from the
model's responsibility altogether.

**Follow-up:** "Name one other PortfolioPilot subtask that's genuinely
nondeterministic and should stay with the model."

**What this proves:** Understands the deterministic/nondeterministic
split as a design principle, not a prompting trick.

---

### 3. (Intermediate) Walk through how you'd decide between a synchronous, asynchronous, and streaming request path for a new LLM feature.

**Strong answer:** Start with who's waiting and how long the work takes.
If nobody is watching in real time (a nightly report, a batch job), use
async — acknowledge immediately, do the work on a queue, notify when
done. If someone's actively waiting and the response is fast (roughly
under a couple of seconds) or can be served from cache, synchronous is
fine. If someone's actively waiting and the response takes longer than
that, stream it — keep one connection open and send tokens as they're
generated, so the user sees progress instead of a blank wait. Getting
this wrong compounds: a synchronous design for a slow, high-traffic
feature (PortfolioPilot v1) creates connection-pool exhaustion under
load, which no amount of prompt tuning fixes.

**Red flag:** Treats the choice as arbitrary or purely a matter of
developer convenience, without reasoning about who's waiting and for
how long.

**Follow-up:** "What does streaming cost you that a synchronous response
doesn't have to worry about?"

**What this proves:** Can reason about request-path design as the first
architectural decision, not an afterthought bolted on after the prompt
is written.

---

### 4. (Intermediate) A teammate says "let's just fine-tune a model on our support transcripts so it knows our product." What's the gap in that reasoning?

**Strong answer:** Fine-tuning is the right tool for locking in a
stable style, format, or specialized behavior that prompting can't
reliably hold — not for teaching a model facts that change over time.
If "knows our product" means facts that get updated (pricing, policies,
current account data), fine-tuning bakes in a snapshot that goes stale
the moment anything changes, and re-fine-tuning on every update is far
more expensive than updating a retrieval corpus or calling a live API.
RAG (for a changing document corpus) or a tool call (for live,
structured data) are the right defaults for "knows current facts";
fine-tuning is the right tool only once the *format or tone* is the
actual problem, not the facts.

**Red flag:** Treats fine-tuning as a general-purpose "make it smarter
about our stuff" lever without distinguishing stable behavior from
changing facts.

**Follow-up:** "If the real goal is a smaller, cheaper model that hits
the same quality bar at high volume, does that change your answer?"

**What this proves:** Understands fine-tuning's actual use case
precisely enough to catch a common, expensive misapplication of it.

---

### 5. (Senior) You're designing a new LLM feature and the product spec doesn't mention failure handling at all. How do you make sure it gets designed in, not bolted on later?

**Strong answer:** Enumerate failure modes per external dependency
before the design is considered final — for every tool call, model
provider, and connection in the request path, write down what happens
when it's slow, wrong, or down, and what the user actually sees if
nothing catches it. Do this at the same time as the request-path and
determinism decisions, not after — a design review that only asks "does
the happy path work" will approve exactly the kind of design that broke
PortfolioPilot at market open. Concretely: pair the failure-mode list
with the six-layer stack from Chapter 1, and make sure Reliability
(Layer 4) has a real, specific answer — a named retry policy, a named
fallback, a named circuit breaker — not "we'll add error handling
later."

**Red flag:** Treats failure handling as something to add after the
happy path is built and demoed, or can't name a concrete failure mode
for a specific component in the design under discussion.

**Follow-up:** "Which of PortfolioPilot's failure modes would you
prioritize fixing first, and why that one before the others?"

**What this proves:** Builds reliability into the design process itself,
rather than treating it as a separate hardening pass after the "real"
design work is done.

---

### 6. (Senior) How would you explain to a product manager why "let's just add a chatbot" isn't a complete architecture decision?

**Strong answer:** "Add a chatbot" answers none of the actual design
questions: how does the response reach the user (sync, async,
streaming) given how they'll actually be waiting; which parts of the
answer have one correct, checkable value versus which parts are
genuinely open to the model's judgment; whether a plain prompt is
enough or the feature actually needs retrieval, fine-tuning, or
multi-step agentic behavior; what happens when a dependency the chatbot
relies on fails; and whether the team can measure cost, quality, and
reliability once it ships. A chatbot is an interface, not an
architecture — the same interface can sit on top of a well-designed
system or a fragile one, and the interface alone tells you nothing
about which one you're getting.

**Red flag:** Can't translate the architectural concerns into
business-relevant terms a PM would care about (a wrong number in a
regulated product, a launch-day outage, a support cost that scales
linearly with usage).

**Follow-up:** "Give one concrete design question you'd need answered
before committing to a launch date."

**What this proves:** Can communicate system-design rigor to a
non-technical stakeholder without resorting to jargon or "trust me."

---

### 7. (Architect) Design a lightweight architecture-decision record (ADR) template that any team at your company must fill out before building a new LLM-powered feature. What does it require, and why?

**Strong answer:** Require, at minimum: (1) the job-to-be-done in one
sentence, and who is waiting on the response; (2) the chosen request
path (sync/async/streaming) with the reasoning; (3) a table of every
subtask the feature performs, marked deterministic or nondeterministic,
with deterministic ones mapped to a specific tool/service; (4) the
architecture choice (prompt/RAG/fine-tune/agent) with an explicit
statement of why the simpler options were rejected, not just why the
chosen one was picked; (5) a failure-mode table per external dependency
with the user-facing behavior when unhandled; (6) a filled-in answer for
each of the six stack layers from Chapter 1, even if some answers are
"deferred, tracked as follow-up work before full-traffic launch." Make
it short enough that a team fills it out in an hour, not a document
nobody completes — the value is in forcing the six explicit decisions,
not in its length. Require a second engineer's review before the design
is considered final, the same review discipline Chapter 1 argued for
prompt changes.

**Red flag:** Proposes an unbounded, heavyweight document that becomes
a checkbox nobody actually reads, or omits the deterministic/
nondeterministic split and the explicit "why not the simpler
architecture" justification — the two places teams most often skip
real reasoning.

**Follow-up:** "How would this ADR differ for an internal, low-stakes
tool versus a customer-facing feature that reports regulated numbers?"

**What this proves:** Architect-level judgment — turns this chapter's
method into an enforceable process that scales across teams, not just a
personal habit.

---

### 8. (Architect) A team wants to add a fully agentic, multi-step LLM system to automate portfolio rebalancing — the model decides what trades to make and executes them. How do you evaluate whether that's the right architecture, and what would you require before approving it?

**Strong answer:** Start from this chapter's decision procedure: is a
plain prompt with tool calling, or at most a fixed-workflow multi-step
pipeline, actually insufficient here? If the real requirement is
"execute a small number of well-defined trade types under known
conditions," a predefined workflow (not a fully autonomous agent) may
satisfy it with far less failure surface. If the task genuinely needs
unknown-length, model-directed reasoning — real portfolio complexity,
conflicting constraints, judgment calls a fixed workflow can't
enumerate — then an agent may be justified, but approval should require:
bounded autonomy (a hard cap on trade value or count per run without
human sign-off), a mandatory human-confirmation step before any
real-money action executes, full tool-use logging sufficient to
reconstruct every decision after the fact, and an evaluation harness
(Chapter 1's Layer 2, built out in Module 3) run against adversarial and
edge-case scenarios before launch — not just happy-path demos. The
default posture for anything with direct financial consequences is
"prove the simpler architecture is insufficient first," not "agents are
the exciting option, let's build one."

**Red flag:** Approves agentic autonomy over real financial actions
without a bounded-autonomy or human-confirmation requirement, or treats
"agent" as inherently more capable rather than as a higher-stakes
design that needs proportionally more guardrails.

**Follow-up:** "What's the smallest version of this feature you'd
approve for a first launch, and what would have to be true before
expanding its autonomy?"

**What this proves:** Can apply the architecture decision under real
stakes, not just in the abstract — and knows that "agent" is a
proportional response to task shape, not a default upgrade.

## Strategy Tips

- Ground every answer in the specific design decision (request path,
  determinism split, architecture choice, failure mode, stack layer),
  not just the name of a pattern — interviewers at every level probe
  past the label.
- For senior/architect questions, always name a concrete trade-off or a
  specific guardrail, not a claim that "agents are more powerful so use
  them." The simplest architecture that satisfies the requirement is
  this chapter's actual answer, and a candidate who reaches for the
  fanciest architecture by default is showing a real gap.
- If you're new to engineering interviews: it's fine to think out loud
  by naming the job-to-be-done first, then walking the method's steps
  in order (request path, determinism split, architecture decision,
  failure modes, stack layers) — that's exactly the reasoning this
  chapter's method modeled.
