# Chapter 10 Interview Questions: Reliability Engineering: Retries, Fallbacks, and Circuit Breakers

Grouped by level — beginner, intermediate, senior, architect. Each includes
a strong answer, a red flag, a follow-up, and what the question actually
proves. This is the plain-text companion to `interview-questions.html`.

---

### 1. (Beginner) Pikeman's BindLine retried every failure five times, immediately, with no delay. What went wrong with that policy?

**Strong answer:** Two separate problems. First, it retried every
failure the same way, including deterministic failures (a malformed
request) that were never going to succeed no matter how many times they
ran — pure wasted cost and time. Second, for the failures that were
genuinely worth retrying (a provider's temporary overload), retrying
immediately, with no delay, added load onto a dependency that was
already struggling — making the real degradation worse and longer, not
better.

**Red flag:** Treats "add a retry loop" as a complete fix on its own,
without asking whether every failure deserves the same treatment or
whether immediate retries have a real cost.

**Follow-up:** "What two separate techniques would each fix one of these
two problems?"

**What this proves:** Understands that a retry policy is a real design
decision with real failure modes, not a default safety net.

---

### 2. (Beginner) What's the difference between a retryable failure and a non-retryable one?

**Strong answer:** A retryable (transient) failure — a timeout, a rate
limit, a temporary server overload — has a real chance of succeeding on
a second attempt, because the condition causing it can change between
attempts. A non-retryable (deterministic) failure — a malformed request,
an invalid resource, bad credentials — will fail identically every
single time, because nothing about the request changes between
attempts. Retrying the second kind wastes cost and time without any
chance of a different outcome.

**Red flag:** Treats all failures the same, or assumes "just retry" is
always a safe default regardless of the failure's cause.

**Follow-up:** "How would you classify an HTTP 429 versus an HTTP 400?
What about a 500?"

**What this proves:** Has the basic vocabulary this whole chapter's
reliability logic depends on.

---

### 3. (Intermediate) Why is exponential backoff with jitter the standard mitigation for retries, instead of a fixed delay between attempts?

**Strong answer:** Exponential backoff (each attempt waits roughly twice
as long as the last) gives a struggling dependency real, growing room to
recover, instead of hitting it again almost immediately. Jitter (a
random amount added to that delay) matters separately: without it, many
independent callers who all failed around the same moment retry at the
exact same moment too, in synchronized waves — close to the same
compounding-load problem immediate retries cause, just delayed by a
fixed interval instead of actually spread out. A fixed delay alone
solves neither problem as well: it doesn't grow to give more room on
persistent trouble, and without jitter it still synchronizes callers.

**Red flag:** Describes backoff without mentioning jitter, or treats
"add a delay" as equivalent to "add exponential backoff with jitter."

**Follow-up:** "What would happen if a thousand independent client
instances all used the exact same backoff schedule with no jitter?"

**What this proves:** Understands both halves of the standard mitigation
and why each half solves a distinct problem.

---

### 4. (Intermediate) A team's fallback quietly returns a secondary model's answer without telling the caller a fallback fired. What's wrong with that, even if the secondary model's answer is usually pretty good?

**Strong answer:** The problem isn't necessarily the secondary model's
quality — it's the missing disclosure. A caller (a human user, a
downstream system, a monitoring dashboard) that can't tell a primary
response from a fallback response has no way to know the real answer
quality might be degraded, and no way to decide whether that matters for
this specific use. Labeling the source and quality of every response —
even when the fallback path is the one that actually fired — is what
lets a caller make an informed decision instead of unknowingly trusting
a weaker path as if it were the primary one.

**Red flag:** Focuses only on whether the secondary model is "good
enough" and misses that the real issue is honesty about which path
answered.

**Follow-up:** "For a use case where the fallback's answer genuinely
doesn't matter to disclose, would you still label it? Why or why not?"

**What this proves:** Understands that a fallback's design isn't
finished once it works — it has to be honestly represented too.

---

### 5. (Senior) Design the reliability controls for a live customer-support chat feature backed by a single model provider, expecting occasional provider-side rate limiting and rare full outages.

**Strong answer:** Start by classifying failures: rate limits and
5xx/timeout errors are retryable; malformed requests and auth errors are
not and should surface immediately. For retryable failures, use
exponential backoff with jitter and a real, bounded attempt limit — not
unlimited retries. Once that limit is hit, or during a detected outage,
fall back: if a secondary provider is configured and tested, route there
with the response clearly labeled as coming from the fallback path; if
not, return an honest, immediate "temporarily unavailable" message
rather than hanging or guessing. Add a circuit breaker shared across all
concurrent chat sessions specifically because many users will be chatting
at once — without it, every session independently retries into the same
ongoing outage, extending and worsening it exactly like Pikeman's
BindLine incident. Tune the breaker's failure threshold and cooldown
against the provider's own real recovery pattern where possible, and
use the half-open trial call to confirm recovery before fully reopening
traffic.

**Red flag:** Proposes only a retry policy, or only a circuit breaker,
without combining both plus a real fallback path.

**Follow-up:** "How would you decide the circuit breaker's failure
threshold and cooldown duration for this specific feature?"

**What this proves:** Can design a complete, layered reliability
strategy rather than reaching for one technique as if it solved the
whole problem alone.

---

### 6. (Senior) A live-tested local model returned two fast, deterministic errors (an invalid-model-name 404, a malformed-request 400) and one highly variable result for a valid request — sometimes timing out past 90 seconds, sometimes succeeding in under 2 seconds. What does this variability tell you about timeout design?

**Strong answer:** The two deterministic errors are easy: they fail
fast and predictably, and a fixed, even short, timeout correctly
classifies them as failures without any ambiguity. The valid-request
case is the harder one: at a short timeout, it looks identical to a
permanently hung dependency, when it might just be a slow but eventually
successful cold start. A single timeout value can't distinguish "this
will never respond" from "this will respond, just not yet" by itself —
which is exactly why retrying (to give a slow-but-working path another
chance) and a circuit breaker watching for a *pattern* of repeated
timeouts (rather than reacting to any single one) are both necessary:
neither a fixed timeout alone nor a single retry alone can tell the two
situations apart reliably.

**Red flag:** Proposes simply "raising the timeout" as a complete fix,
without addressing that a longer timeout still can't distinguish a slow
success from a genuine hang on any single call.

**Follow-up:** "How would you decide whether three consecutive timeouts
from the same dependency should trip a circuit breaker, versus just
being three unlucky slow cold starts?"

**What this proves:** Reasons about the real limits of a single
measurement and reaches for a stateful, pattern-based tool (a circuit
breaker) instead of trying to tune one number to solve an inherently
ambiguous problem.

---

### 7. (Architect) You're setting reliability standards across an organization running dozens of LLM-powered features against several model providers. What do you require?

**Strong answer:** Require every integration to classify its own
failures as retryable or not before any retry logic ships — no blanket
"retry everything" policy. Require exponential backoff with jitter and a
real, bounded attempt limit for every retry path, with no unlimited
retry loops anywhere. Require a defined, honestly-labeled fallback for
every feature that can't tolerate a hard failure — a secondary model, a
cached/degraded response, or a clear failure message, chosen
deliberately per feature rather than defaulted. Require a shared circuit
breaker per dependency wherever multiple concurrent callers exist,
specifically to prevent the retry-storm-across-many-callers failure mode
this chapter's own hook demonstrated, with a documented cooldown and
half-open trial policy tuned to that dependency's real recovery pattern.
Require a periodic audit of failure classifications and thresholds,
since a provider's own error behavior and rate limits can change over
time — the same "measure, don't guess, and don't assume it stays true"
discipline this course applies to regressions, cost, and latency alike.

**Red flag:** Proposes a single blanket policy ("always retry three
times" or "always add a circuit breaker") instead of requiring
per-dependency classification and deliberate, disclosed choices.

**Follow-up:** "How would you audit, org-wide, whether a team's fallback
path is actually being honestly disclosed to callers, not just
technically working?"

**What this proves:** Architect-level judgment — converts ad hoc,
copy-pasted retry code into a governed, measured reliability practice
that correctly separates retryable from non-retryable failures and
protects shared dependencies from concentrated caller load.

---

### 8. (Architect) A team proposes wrapping every single function call in their codebase — including in-memory, local-only operations with no network involved — with the same circuit breaker used for their model-provider calls. How do you respond?

**Strong answer:** Push back on applying the pattern universally. A
circuit breaker exists to solve a specific, real problem: many
independent callers hammering a remote dependency that can fail, hang,
or degrade in ways a client can't control, where continuing to call it
risks compounding an ongoing problem and exhausting shared resources.
An in-memory, local-only operation doesn't have that failure shape at
all — it doesn't fail the way a remote dependency does, and wrapping it
in a circuit breaker adds real overhead and complexity for a risk that
doesn't exist there. The same judgment this chapter applied to
Corrigan's own single-caller nightly report — recognizing when a
technique's core mechanism doesn't fit a specific case — applies here at
a larger scale: require a real justification (multiple concurrent
callers, a genuinely failure-prone remote dependency) before adding a
circuit breaker anywhere, not "wrap everything" as a blanket policy.

**Red flag:** Either approves wrapping everything without asking whether
the failure mode circuit breakers solve actually applies, or rejects
circuit breakers everywhere without acknowledging they're the right
tool for genuinely shared, failure-prone remote dependencies.

**Follow-up:** "What's the real cost of adding a circuit breaker where
its core mechanism doesn't apply, beyond just extra code?"

**What this proves:** Applies the pattern-fit judgment at the
organizational level, not just within one project — knows a good pattern
misapplied broadly becomes its own maintenance and complexity problem.

---

## Strategy Tips

- Ground every answer in a specific mechanism this chapter teaches
  (retryable-vs-deterministic classification, exponential backoff with
  jitter, honest fallback labeling, the circuit breaker's three states),
  not just the phrase "make it more resilient" — interviewers probe past
  that phrase to "which specific failure mode does this technique
  prevent?"
- For senior/architect questions, always name a concrete mechanism (why
  immediate retries compound an overload, why a circuit breaker's
  half-open state matters, why a single-caller job doesn't need one)
  rather than an abstract claim that "reliability matters."
- If you're new to engineering interviews: it's fine to think out loud by
  naming which of this chapter's three layers (retry/backoff, fallback,
  circuit breaker) a question is really asking about first, then
  reasoning from there — most reliability questions map cleanly onto one
  or a combination of the three.
