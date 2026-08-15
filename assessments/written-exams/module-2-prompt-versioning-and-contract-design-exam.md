# Module 2 Written Exam: Prompt Versioning + Contract Design

Covers Chapter 3 ("Prompt Engineering as Software") and Chapter 4
("Structured Output and Tool-Calling Contracts") — the curriculum map's
stated Module 2 assessment. Also available as a styled HTML page:
`module-2-prompt-versioning-and-contract-design-exam.html`.

**Coverage:** Chapter 3's five-part discipline (versioning, composition,
prompt/code separation, before/after testing, diff review) and its
six-step prompt-change workflow; Chapter 4's contract-design discipline
(strict-mode schema design, tool-calling contracts, validating before
use, handling malformed output, versioning the contract itself) and its
six-step contract-design workflow.

**Assessment type:** Self-graded written exam — multiple choice plus
short-answer/scenario questions. No hidden grading server; work through
every question, then check your reasoning against the answer key at the
bottom. This mirrors the self-check discipline every project in this
course already uses (structural checks plus a reference solution to
compare reasoning against, not an opaque score).

**Instructions:** Answer every question before checking the key. For
scenario questions, write a real answer in your own words — a passing
answer should name the specific chapter mechanism involved (versioning,
composition, strict mode, business-rule validation, etc.), not just
assert that "best practices" were followed.

---

## Part A — Prompt Versioning (Chapter 3)

### A1. Multiple choice

In Chapter 3's ReplyForge incident, which single missing safeguard would
have caught the disclaimer regression *before* it reached any customer,
independent of which tickets the engineer happened to spot-check?

- (a) A faster model
- (b) A longer, more detailed base-tone instruction
- (c) A before/after check run against a representative case from every
  category the changed piece composes into
- (d) Increasing the token limit on the response

### A2. Multiple choice

Per Chapter 3, what is the concrete, mechanical difference between
"versioning" a prompt and just adding a changelog comment at the top of
the file?

- (a) There is no real difference — both accomplish the same thing
- (b) Versioning requires a named revision with a record of what changed
  and why, tied to the ability to reload any prior version on demand —
  a changelog comment doesn't give you that reload/rollback property
- (c) A changelog comment is strictly better because it doesn't require
  extra tooling
- (d) Versioning only matters for code, not for prompt text

### A3. Short answer / scenario

A team already runs a before/after output check on every prompt change
before shipping. A colleague argues a second person reading the diff is
now redundant, since the output already looks correct in testing.
Using Chapter 3's own reasoning, explain what a diff review catches that
a before/after output check alone cannot, and give a concrete example
grounded in the ReplyForge incident.

### A4. Short answer / scenario

You inherit a single-string, unversioned system prompt for a live
production feature. Using Chapter 3's six-step workflow, describe the
first three concrete actions you would take, in order, and why the order
matters.

<div class="code-window">
  <div class="code-window-bar">
    <span class="dot red"></span><span class="dot yellow"></span><span class="dot green"></span>
    <span class="filename">the inherited prompt (for reference)</span>
  </div>
  <pre><code>SYSTEM_PROMPT = (
    "You are a helpful assistant for Contoso Support. Be friendly and "
    "concise. Never promise a refund without checking the 30-day policy. "
    "If the customer is angry, de-escalate first."
)</code></pre>
</div>

---

## Part B — Contract Design (Chapter 4)

### B1. Multiple choice

Per Chapter 4, which of the following is required for a JSON schema
object to be strict-mode compliant?

- (a) Every field must have a default value
- (b) `additionalProperties` must be set to `false`, and every field must
  appear in `required` (optional fields modeled as an explicit nullable
  type)
- (c) The schema must avoid using enums entirely
- (d) The schema must be under 10 fields total

### B2. Multiple choice

In the lesson's Gladstone Benefits incident, BenefitsBot's tool always
returned a schema-correct `"domestic_partner"` value. What was the
actual root cause of the incident?

- (a) The model hallucinated an invalid enum value
- (b) The downstream HRIS ingestion code silently defaulted any
  unrecognized relationship value to "child" instead of validating and
  rejecting it, and the two sides of the contract weren't versioned or
  updated together
- (c) The prompt was not versioned
- (d) The tool call exceeded a token limit

### B3. Short answer / scenario

A teammate says: "our tool calls are always strict-mode schema-valid, so
we don't need any other validation." Using Chapter 4's own distinction,
explain the gap in that reasoning, and give one concrete example (not
from the lesson) of a rule a JSON schema cannot express.

### B4. Short answer / scenario

Design the malformed-output handling for a new tool-calling contract at
a fictional company of your choosing, using Chapter 4's four-layer
approach (independent schema re-validation, business-rule validation,
bounded retry with specific feedback, explicit fallback). Be concrete:
name what the fallback actually does when the retry budget is
exhausted.

### B5. Short answer / scenario

<div class="code-window">
  <div class="code-window-bar">
    <span class="dot red"></span><span class="dot yellow"></span><span class="dot green"></span>
    <span class="filename">a proposed schema diff</span>
  </div>
  <pre><code>  "properties": {
    "payment_method": {
-     "enum": ["credit_card", "ach"]
+     "enum": ["credit_card", "ach", "wire_transfer"]
    }
  },
- "required": ["employee_id", "amount", "payment_method"]
+ "required": ["employee_id", "amount", "payment_method"]
  # (unchanged -- payment_method still required either way)</code></pre>
</div>

A schema change widens the `payment_method` enum to add `"wire_transfer"`.
Using Chapter 4's contract-versioning discipline (reused directly from
Chapter 3's diff-review checklist), name the one question a reviewer
must ask about this diff before approving it, and explain what could go
wrong if that question isn't asked.

---

## Part C — Integration (Both Chapters)

### C1. Short answer / scenario

Explain, in your own words, why Chapter 4 is not a repeat of Chapter 3's
material, even though both chapters are about "changing something a
production system depends on safely." Name the specific thing each
chapter's discipline is protecting: what Chapter 3's process protects,
and what Chapter 4's contract enforcement protects that Chapter 3's
process alone would not have caught in the Gladstone incident.

### C2. Short answer / scenario

A schema change (Chapter 4's material) also happens to include a prompt
wording change in the same tool's system instructions (Chapter 3's
material) — for example, a new tool schema field paired with an updated
instruction telling the model when to use it. Walk through how you would
apply both chapters' disciplines together to ship this one change
safely, naming at least one step from each chapter's workflow.

---

## Answer Key

<details class="qa-item">
<summary>Click to reveal the answer key</summary>

**Part A:**

- **A1:** (c). A before/after check against every composed category
  (not just the complaint's category) is the specific safeguard that
  would have caught the returns_refund disclaimer regression before it
  shipped — Chapter 3, Section 6.
- **A2:** (b). Versioning gives you a named revision plus the ability to
  reload any prior version, not just a note about what changed —
  Chapter 3, Section 3 ("A prompt is a versioned software artifact").
- **A3:** A strong answer explains that a before/after check only tells
  you what happened in the specific test cases you ran — it can't reason
  about *why* a change might regress something untested. A diff review
  inspects the change's mechanism directly (does it alter the output
  contract, shift instruction priority, weaken a guardrail) — exactly
  the "weakened-guardrail" pattern that broke ReplyForge's disclaimer,
  visible to a reviewer looking for it regardless of which two tickets
  were spot-checked.
- **A4:** A strong answer follows Chapter 3's ordered workflow: (1) stop
  editing the live string directly — give the current text a real,
  named starting version; (2) split any undifferentiated text into
  named, composable pieces (here: role/tone, refund-policy guardrail,
  de-escalation instruction are three separately identifiable concerns
  even in one string); (3) identify every place each piece is used
  before proposing any change. Order matters because skipping straight
  to "make the edit" without first establishing a version and
  composition structure reproduces exactly ReplyForge's failure mode.

**Part B:**

- **B1:** (b). `additionalProperties: false` plus every field in
  `required` (or modeled as an explicit nullable type) — Chapter 4,
  Section 4, per both OpenAI's and Anthropic's cited documentation.
- **B2:** (b). The model side worked correctly the entire time; the bug
  was the downstream code's silent default and the lack of a shared,
  versioned enforcement boundary between the two systems — Chapter 4's
  hook and Section 3.
- **B3:** A strong answer states that strict mode guarantees shape
  (fields, types, enum membership) but cannot express a cross-field or
  cross-system business rule. A concrete example beyond the lesson's:
  "the schema can require a numeric `discount_percent` field, but it
  cannot enforce that the field is only present when a separate
  `is_promotional` boolean is true" — a real cross-field constraint no
  JSON schema type rule captures on its own, needing a business-rule
  layer, per Chapter 4 Section 6.
- **B4:** A strong answer names all four layers concretely: independent
  re-validation of the response against the same schema on the
  receiving side (not just trusting provider strict mode); a
  business-rule layer for anything the schema can't express; a bounded
  retry (e.g., 2 attempts) that feeds the *specific* validation error
  back to the model as context, not a generic retry; and an explicit
  fallback once the budget is exhausted — for example, routing to a
  human reviewer or returning a clear, visible error to the caller,
  never silently defaulting a value.
- **B5:** The reviewer must ask: "does this change widen what the model
  can emit (or a downstream system will accept) without a matching
  change on every other real consumer of this schema?" Even though
  `payment_method` stays in `required` either way, if only the
  model-facing tool schema is updated and the payment-processing
  system's own validator still rejects (or worse, silently mishandles)
  `"wire_transfer"`, the exact Gladstone-shaped gap recurs: a
  schema-valid value the model correctly returns, that a second,
  un-updated consumer doesn't actually support yet — Chapter 4, Section
  8, directly reusing Chapter 3's diff-review checklist.

**Part C:**

- **C1:** A strong answer states that Chapter 3's process (versioning,
  composition, before/after checks, diff review, staged rollout)
  protects against an *unsafe change process* — a prompt edited live,
  untested, unreviewed. Chapter 4's contract enforcement protects
  against a *contract with no shared enforcement boundary* — even a
  perfectly versioned, reviewed change on the model side (as
  Gladstone's arguably was) can still cause an incident if the
  receiving system's validation isn't part of the same contract. Doing
  Chapter 3's process correctly on a schema change does not, by itself,
  guarantee every real consumer of that schema was identified and
  updated together — that's specifically Chapter 4's job.
- **C2:** A strong answer names at least one concrete step from each:
  from Chapter 3, identify every place the changed instruction is
  composed into and run a before/after check against each; from Chapter
  4, name every real consumer of the changed schema field (not just the
  model-facing tool definition) and confirm each accepts the new field
  before shipping. Both changes should ship as one versioned, diff-
  reviewed unit with a staged rollout — not as two independently
  reviewed changes that happen to land in the same deploy.

</details>
