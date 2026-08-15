# Chapter 1 Interview Questions: The LLM Engineering Stack

Grouped by level — beginner, intermediate, senior, architect. Each includes
a strong answer, a red flag, a follow-up, and what the question actually
proves. This is the plain-text companion to `interview-questions.html`.

---

### 1. (Beginner) Why isn't a good prompt the same thing as a production-ready LLM feature?

**Strong answer:** A good prompt only proves the model can produce the
right output for the examples you happened to try. Production-readiness
needs the six-layer stack around it: the prompt versioned and reviewed,
a real evaluation process measuring quality across representative
inputs (not a handful eyeballed by one engineer), a cost/latency budget,
a plan for when the model call fails or drifts, a safe way to ship a
change, and enough observability to see what's happening once it's
live. A prompt that "works" in a demo says nothing about any of those.

**Red flag:** Treats "the prompt works" and "the feature is
production-ready" as the same claim, or can't name what else would be
needed beyond a good prompt.

**Follow-up:** "Name one of the six stack layers and the specific
failure it prevents."

**What this proves:** Understands this course's central distinction —
prompting skill and production engineering discipline are different
skills, and the second one is this course's actual subject.

---

### 2. (Beginner) In the lesson's hook, Priya's prompt change worked exactly as written and still caused a production incident. How is that possible?

**Strong answer:** The prompt change asked the model to be warmer and
more conversational, and the model did exactly that — the incident
wasn't a model bug. The warmth sometimes added text outside the
required JSON object, which broke a zero-tolerance parser downstream,
and longer completions cost more per request. Both failures came from
missing engineering layers (no evaluation against a representative
sample, no fallback for malformed output, no cost baseline to compare
against) around a prompt that did what it was told.

**Red flag:** Assumes the incident means the model "hallucinated" or
"broke," rather than recognizing the model behaved as instructed and
the surrounding system had no safeguards.

**Follow-up:** "Which two stack layers, if either had existed, would
have caught this before it reached 100% of traffic?"

**What this proves:** Separates "the model misbehaved" from "the system
around the model had no engineering discipline" — a distinction that
matters for where you actually invest to fix it.

---

### 3. (Intermediate) Walk through why "the LLM is nondeterministic" changes how you'd test a prompt change compared to testing a normal code change.

**Strong answer:** A normal code change gets a deterministic unit test —
same input, same expected output, every time. An LLM's output for the
same input varies across calls, and "correct" is often a spectrum
(tone, accuracy, format adherence) rather than a single assertable
value. That means testing a prompt change needs a representative
sample of real inputs (a golden set) and a grading method suited to a
spectrum (rubric-based scoring, an LLM-as-judge, or human review) —
not a single hand-picked example checked by eye, which is exactly what
failed in the lesson's hook.

**Red flag:** Suggests a single test case or a single "looks right"
check is sufficient, the same way it might be for deterministic code.

**Follow-up:** "What would you put in a golden set for a support-ticket
summarizer, and why would 'three calm, short tickets' be a bad choice?"

**What this proves:** Understands why Module 3 (evaluation-driven
development) is a distinct discipline, not just "more unit tests."

---

### 4. (Intermediate) A teammate says "we don't need staged rollout for prompt changes — if something's wrong, we'll just roll back." What's the gap in that reasoning?

**Strong answer:** Rolling back after the fact still means every
production request was exposed to the bad change until someone
noticed — which, per the lesson's hook, took three days. Staged
rollout (a canary at a small traffic percentage, compared against the
current version before expanding) catches the problem while the blast
radius is still small, instead of after it's already 100%. "We'll roll
back" is a plan for damage control; staged rollout is a plan for
limiting the damage in the first place — they're not substitutes for
each other, and a mature process has both.

**Red flag:** Treats "we can roll back" as equivalent to "we have a
staged rollout," without distinguishing blast-radius prevention from
post-hoc cleanup.

**Follow-up:** "How would you decide what percentage to start a canary
at, and what would make you expand it?"

**What this proves:** Understands deployment as risk management over
exposure, not just a fast-undo button.

---

### 5. (Senior) You inherit an LLM feature with a strong prompt and nothing else — no eval, no cost tracking, no reliability layer, no staged deploys, no observability. Where do you start, and why?

**Strong answer:** Start with evaluation and observability together,
not in isolation: evaluation (even a rough golden set) tells you
whether a change is safe before shipping, and observability tells you
what's actually happening in production right now, including whatever
gaps already exist. Without observability, you're diagnosing the other
four layers blind; without evaluation, you can't safely improve
anything you find. Cost/latency and reliability come next because
they're usually the most measurable and least controversial fixes.
Deployment (staged rollout) is valuable but has the smallest blast
radius reduction if the other layers are still weak — a canary doesn't
help much if you have no way to tell whether the canary is behaving
differently from the baseline.

**Red flag:** Picks one layer in isolation without justifying the
ordering, or claims all six layers are equally urgent with no
prioritization logic.

**Follow-up:** "If you only had budget for two of the six layers this
quarter, which two, and what would you explicitly accept as residual
risk?"

**What this proves:** Can prioritize production-readiness work under
real constraints, not just list all six layers as equally important.

---

### 6. (Senior) How would you explain to a skeptical engineering manager why an LLM feature needs different operational discipline than a typical REST API integration?

**Strong answer:** A typical REST API integration is deterministic (same
request, same response) and has a stable, well-understood cost and
latency profile you can capacity-plan around. An LLM call is
nondeterministic (output varies call to call), the correctness of a
given output is graded on a spectrum rather than pass/fail, cost and
latency both scale with the length of input and output in ways that
can shift silently when a prompt or model changes, and a "successful"
200-status response can still contain content that's subtly wrong in a
way no HTTP status code would ever surface. The operational discipline
has to account for all of that — the underlying practices (versioning,
testing, monitoring, staged rollout) are the same ones good engineering
already does, applied to a component that behaves differently from
what those practices were originally designed around.

**Red flag:** Argues "it's just another API call" or can't name a
specific way an LLM call's failure modes differ from a typical REST
integration's.

**Follow-up:** "Give a concrete example of a '200 OK' LLM response that
is still a real production incident."

**What this proves:** Can communicate the real, structural difference
to a non-specialist stakeholder without hand-waving "AI is different."

---

### 7. (Architect) Design an org-wide "production readiness" gate that every team's LLM-powered feature must pass before its first full-traffic deploy. What does it check, and why?

**Strong answer:** Frame the gate around the six-layer stack as concrete,
checkable criteria, not vague principles: (1) the prompt lives in
version control with required review on any change; (2) a golden set
exists with defined pass/fail or scoring criteria, run automatically on
every prompt/model change; (3) a per-request cost and latency budget is
defined and measured, with an alert threshold; (4) a documented
fallback/retry policy exists for model-call failure and malformed
output; (5) the first production exposure is a bounded canary with a
defined comparison metric and expansion criteria, not 100% on day one;
(6) structured per-request logging (prompt version, cost, latency,
enough of the output to reconstruct an incident) feeds a real-time
monitor, not just an access log. Make it a checklist a team self-attests
against with evidence (a link to the golden set, the canary dashboard),
not a subjective sign-off — and allow an explicit, documented exception
process for genuinely low-stakes features, so the gate doesn't become
theater that teams route around.

**Red flag:** Proposes a vague "review board" with no concrete,
checkable criteria, or a gate so heavy that every team would need to
seek an exception, defeating its purpose.

**Follow-up:** "How would this gate differ for a low-stakes internal
tool versus a customer-facing feature that can take financial action?"

**What this proves:** Architect-level judgment — turns a mental model
into an enforceable, proportionate organizational process, not just a
personal checklist.

---

### 8. (Architect) A leadership team asks: "we ran a security review and a code review on this LLM feature — isn't that enough?" How do you explain what those reviews don't cover?

**Strong answer:** A security review (per `ai-security-for-everyone`'s
own scope) checks whether the system is safe from adversarial misuse —
prompt injection, data exposure, excessive agency. A code review checks
whether the deterministic code around the model call is correct. Neither
answers the questions this chapter's stack is built to answer: is a
non-adversarial, well-intentioned prompt change safe to ship (Evaluation),
what does normal operation actually cost at real volume (Cost/Latency),
what happens when the provider itself has a bad day with no attacker
involved (Reliability), how does a change reach users safely (Deployment),
and can the team see a regression before a customer reports it
(Observability). These are complementary review types, not substitutes —
this chapter's hook, Northfield's incident, involved no attacker and
would have sailed through both a security review and a code review
untouched, because nothing in it was adversarial or a bug in
hand-written code.

**Red flag:** Claims security review or code review already covers
production engineering discipline, or can't name a concrete failure
mode neither review would catch.

**Follow-up:** "Where in your org's existing review process would you
insert an evaluation-harness check, and who owns maintaining the golden
set over time?"

**What this proves:** Can position this course's discipline correctly
relative to adjacent disciplines (security, code quality) without
conflating them or claiming this course's scope covers everything.

## Strategy Tips

- Ground every answer in a specific stack layer's mechanism, not just
  its name — interviewers at every level probe past the label.
- For senior/architect questions, always name a concrete trade-off or
  prioritization, not a claim that every layer matters equally. A
  framework that treats all six layers as equally urgent in every
  context is itself a red flag.
- If you're new to engineering interviews: it's fine to think out loud
  by naming the specific failure mode first ("what would actually go
  wrong here, and which layer would have caught it") — that's exactly
  the reasoning this chapter's walkthrough modeled.
