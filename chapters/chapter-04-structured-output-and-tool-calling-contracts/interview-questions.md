# Chapter 4 Interview Questions: Structured Output and Tool-Calling Contracts

Grouped by level — beginner, intermediate, senior, architect. Each includes
a strong answer, a red flag, a follow-up, and what the question actually
proves. This is the plain-text companion to `interview-questions.html`.

---

### 1. (Beginner) In the lesson's hook, Gladstone's BenefitsBot always returned the correct "domestic_partner" value, but dependents still got mis-enrolled as "child." Was that a model bug?

**Strong answer:** No — the model side of the contract worked exactly as
intended the whole time. The bug was entirely on the downstream side:
the HRIS ingestion code defaulted any relationship value it didn't
recognize to "child" instead of rejecting it, and the tool wasn't in
strict mode, so nothing forced the two sides of the contract (what the
model could emit, what the downstream code accepted) to stay in sync.
The fix isn't a smarter model — it's enforcing the schema on the
receiving end and treating an unrecognized value as an error, not a
default.

**Red flag:** Blames the model for "not being careful enough" with the
enum value, rather than identifying that the downstream code silently
substituted a default instead of validating and rejecting.

**Follow-up:** "Name the one specific line of code that caused this
incident, and what it should have done instead."

**What this proves:** Understands the chapter's core distinction —
schema-correct model output is not the same as a safe end-to-end
contract; the receiving side has to enforce it too.

---

### 2. (Beginner) What does "strict mode" concretely require in a JSON schema, per this chapter?

**Strong answer:** Every object in the schema must set
`additionalProperties` to `false`, and every field must appear in the
`required` array — an optional field is modeled as an explicit nullable
type (e.g., `{"type": ["string", "null"]}`) rather than simply omitted
from `required`. This removes an entire class of failures at generation
time: a model can't emit an extra, unlisted field, and it can't silently
omit a field the schema expects, the same guarantee OpenAI's and
Anthropic's own documentation both describe.

**Red flag:** Describes strict mode as "the model tries harder to
return good JSON" rather than naming the specific mechanical
requirements (additionalProperties: false, every field in required).

**Follow-up:** "If a field is genuinely optional, how do you model it
in a strict-mode schema without leaving it out of required?"

**What this proves:** Knows the actual mechanism, not just that "strict
mode makes output more reliable" as a vague claim.

---

### 3. (Intermediate) A teammate says: "our tool calls are always strict-mode schema-valid, so we don't need any other validation." What's the gap in that reasoning?

**Strong answer:** Strict mode guarantees shape — the right fields, the
right types, enum membership — but it cannot express or enforce a
cross-field or cross-system business rule, like "this enum value must
also be one the downstream system currently recognizes," or "if this
field is true, this other field must be larger than that one." A
response can pass every schema check and still be wrong in exactly this
way — Gladstone's incident is a real example: "domestic_partner" was a
perfectly valid enum value on the schema, but the downstream system
didn't actually accept it yet. That gap needs its own business-rule
validation layer, checked independently, not assumed to be covered by
schema validation.

**Red flag:** Treats "schema-valid" and "correct" as synonyms, or can't
give a concrete example of a rule a JSON schema can't express.

**Follow-up:** "Give one more example, beyond the lesson's, of a
business rule a JSON schema literally cannot enforce."

**What this proves:** Understands the schema-valid-versus-correct
distinction as a real engineering gap, not just a lesson slogan.

---

### 4. (Intermediate) Your dispatcher validates a tool call's arguments against its schema, then executes the handler, then logs the result. A colleague wants to move schema validation to happen *after* the handler runs, "since it's faster to just try it and see." What's wrong with that?

**Strong answer:** Validating before execution is what actually prevents
a malformed or out-of-contract call from having any real-world effect —
moving it after execution means the handler (which might write to a
database, call a payment API, or submit an HRIS change) has already run
on unvalidated input by the time anything checks it. This is exactly the
"parse safely, validate before execution, then route through a
dispatcher that only calls expected functions with validated inputs"
sequence the chapter's cited sources describe, specifically framed as
preventing unpredictable or unsafe execution. "Faster" isn't a
meaningful tradeoff here — the entire point of validating first is that
a rejected call costs nothing, while an executed-then-rejected call may
already be irreversible.

**Red flag:** Treats validation ordering as a pure performance question
without recognizing that post-execution validation can't undo a side
effect that already happened.

**Follow-up:** "Name one Gladstone-shaped consequence of validating
after execution instead of before."

**What this proves:** Understands validate-before-use as a safety
property, not a style preference or a performance knob.

---

### 5. (Senior) Your team ships structured-output contracts to several downstream consumers. A schema change (widening an enum) passes all your tests. Is it safe to ship?

**Strong answer:** Not necessarily — "passes all our tests" only tells
you the model-facing side works with test data you thought to write.
The real question is whether every actual consumer of that schema (not
just the one your team owns) has been identified and updated in the
same versioned change. Gladstone's incident happened with a change that
almost certainly "passed tests" on the model side; it failed because a
second consumer, owned by a different team, was never touched. Before
shipping, name every real consumer of the schema, confirm each one
accepts the widened value, and ship progressively so a gap surfaces on
a small fraction of traffic instead of everywhere at once.

**Red flag:** Equates "our tests pass" with "safe to ship" without
asking who else depends on this schema.

**Follow-up:** "How would you discover, systematically, every real
consumer of a given schema in a system you didn't build?"

**What this proves:** Recognizes that a contract's safety depends on
every party to it changing together, not just the side you control.

---

### 6. (Senior) You're designing the malformed-output handling for a new tool-calling contract. What do you build, and in what order?

**Strong answer:** First, independent schema re-validation on the
receiving side, not just trust in the provider's strict-mode
enforcement — providers can't enforce everything a schema conceptually
means (cross-field rules, external allow-lists). Second, a business-rule
validation layer for anything the type system can't express. Third, a
bounded retry path where a failed validation feeds the *specific* error
back to the model as context, not a generic "try again." Fourth, a hard
retry budget with an explicit, visible fallback — for example, escalate
to a human reviewer — so a persistent failure never becomes a silent
default or an infinite loop. Skipping straight to "just retry a few
times" without the validation layers first means you're retrying
against an incomplete definition of "valid."

**Red flag:** Proposes retries without first establishing what specific,
actionable validation failure triggers them, or has no fallback once
the retry budget is exhausted.

**Follow-up:** "What's the difference between a retry-with-feedback loop
and just calling the model again with the same prompt?"

**What this proves:** Can design malformed-output handling as a layered
system, not a single retry loop bolted on as an afterthought.

---

### 7. (Architect) Design a governance process for structured-output contracts across an organization with many teams building tool-calling features against shared internal systems (like Gladstone's HRIS). What do you require?

**Strong answer:** Treat every schema as a versioned API surface with a
named owner, the same discipline a real internal API gets. Require:
(1) every schema is strict-mode compliant by default, no exceptions
without a documented reason; (2) every schema change lists every real
consumer, discovered systematically (e.g., a registry or contract-test
suite that runs each schema against each system that claims to consume
it), not just the consumer the requesting team happens to own;
(3) a change to a schema and every affected consumer ships as one
versioned, diff-reviewed unit — never independently; (4) contract tests
run in CI so a schema/consumer mismatch fails a build instead of
reaching production; (5) every integration has an independent
business-rule validation layer and a bounded retry-with-fallback path,
audited on a schedule, not just at launch. This turns Gladstone's
incident from something that could recur silently in any of a dozen
integrations into something CI catches before it ships.

**Red flag:** Proposes a purely advisory guideline ("teams should
remember to update all consumers") with no enforcement mechanism, which
is exactly the gap that let Gladstone's incident happen in the first
place.

**Follow-up:** "How would contract tests in CI have specifically caught
Gladstone's incident before it shipped?"

**What this proves:** Architect-level judgment — converts a
single-engineer discipline into an enforced, org-wide process with real
teeth (CI, ownership, discovery), not just a shared checklist.

---

### 8. (Architect) A team wants an LLM to be able to call an increasingly large and dynamic set of internal tools, with new tools added by different teams on an ongoing basis. How do you keep the output contract reliable as the tool surface grows, given everything this chapter covers?

**Strong answer:** Scale the same disciplines rather than abandoning
them under growth pressure. Every tool schema is strict-mode compliant
and independently discoverable (a registry, not tribal knowledge) so a
new team can find and reuse an existing contract instead of inventing a
near-duplicate. Ownership is explicit per schema, so "every real
consumer" has a concrete person to notify on a change, not an
open-ended search. Contract tests run automatically against every
registered consumer whenever a schema changes, so growth doesn't
silently outpace anyone's ability to manually track who depends on
what. Business-rule validation and retry-with-fallback paths are
implemented once, as shared infrastructure every new tool integration
uses by default, rather than reinvented — and inconsistently — by each
team. The goal is making the safe path the easy path as the system
scales, not relying on every new team independently rediscovering this
chapter's discipline from scratch.

**Red flag:** Assumes growth is purely a tooling/scale problem and
doesn't address the governance and ownership gap that let a
Gladstone-shaped incident happen with even a small number of
consumers.

**Follow-up:** "What's the first thing that breaks if a new team skips
the shared retry-with-fallback infrastructure and builds their own
ad hoc version?"

**What this proves:** Can reason about how a single-contract discipline
needs to become organizational infrastructure to hold up under real
growth, not just repeat the same steps at a larger scale.

## Strategy Tips

- Ground every answer in the specific safeguard (strict mode,
  independent re-validation, business-rule layer, bounded retry with
  fallback, contract versioning across every consumer), not just the
  name of the discipline — interviewers at every level probe past "we
  validate our output" to "what would that have actually caught in this
  specific incident."
- For senior/architect questions, always name a concrete mechanism (a
  specific consumer, a specific business rule, a specific CI check)
  rather than an abstract claim that "validation is good practice."
- If you're new to engineering interviews: it's fine to think out loud
  by naming which of the chapter's six ordered steps a question is
  really asking about first, then reasoning from there — that's exactly
  the structure this chapter's own method models.
