# Chapter 8 Interview Questions: Cost Engineering: Tokens, Caching, and Model Routing

Grouped by level — beginner, intermediate, senior, architect. Each includes
a strong answer, a red flag, a follow-up, and what the question actually
proves. This is the plain-text companion to `interview-questions.html`.

---

### 1. (Beginner) Kettleford's InsightLoop answered every question correctly, and its bill still quadrupled. How is that possible?

**Strong answer:** Correctness and cost are separate failure axes. A
feature can produce a right answer on every single request and still be
unsustainably expensive, because cost is driven by how many tokens each
request uses and how many requests happen — not by whether the answers
are right. Nothing about a wrong answer or a broken feature would have
shown up in testing or in a demo; the only way to see the problem is a
direct cost measurement, and a monthly invoice only shows it after the
spend already happened.

**Red flag:** Assumes a rising bill must mean something is broken, rather
than recognizing that a fully correct system can still be an expensive
one by design.

**Follow-up:** "What measurement would have caught this before the
invoice did?"

**What this proves:** Understands that cost is an independent engineering
concern from correctness, not a byproduct of something being wrong.

---

### 2. (Beginner) Name two concrete things (not "the model is expensive") that make an LLM feature's token usage grow without anyone intending it to.

**Strong answer:** A system prompt resent in full on every single call,
even though its content never changes between requests. And unbounded
conversation history — if a multi-turn chat resends every prior turn on
every new call, the cost of the conversation grows faster than linearly
as it gets longer, not just proportionally to the number of turns.

**Red flag:** Only names "using a big model" as the cause, missing that
token waste can dominate the bill independent of which model is chosen.

**Follow-up:** "If you could only fix one of the two, which would you fix
first, and how would you decide?"

**What this proves:** Can name specific, fixable mechanisms rather than a
vague sense that "AI is expensive."

---

### 3. (Intermediate) What's the difference between exact-match caching and semantic caching, and what's the real cost of choosing the semantic kind?

**Strong answer:** Exact-match caching only serves a cached response when
the incoming request is byte-for-byte (or normalized-textually) identical
to a prior one — it's safe by construction, but only catches literal
repeats. Semantic caching matches by embedding similarity, catching far
more repeats (different wording, same meaning), but introduces a real,
non-optional risk: a similarity threshold that's too loose serves a
cached answer for a question that wasn't actually the same question, and
that failure is invisible — it returns a normal, confident-looking
response with no sign anything's wrong.

**Red flag:** Describes semantic caching as a strict upgrade over
exact-match with no downside, or as a setting you can safely turn on by
default.

**Follow-up:** "Which of your own systems would you never turn semantic
caching on for, regardless of the savings?"

**What this proves:** Understands semantic caching's savings and its
accuracy risk as a real, connected trade-off, not two separate facts.

---

### 4. (Intermediate) A team wants to route "simple" requests to a cheaper model. What's the hardest part of actually building that?

**Strong answer:** Not the routing logic itself — the hard part is
correctly deciding what "simple" means for a specific task in the first
place. A classifier that's too aggressive quietly under-serves genuinely
hard requests with the same invisible failure shape as a bad cache hit: a
confident, normal-looking answer that's actually wrong. A classifier
that's too conservative escalates almost everything and captures none of
the savings. This needs real calibration against labeled examples of what
actually needed escalation, and an honest default to escalate whenever
the classifier's own confidence is low.

**Red flag:** Treats routing as purely an infrastructure/plumbing problem
and skips past the classification-accuracy problem underneath it.

**Follow-up:** "How would you generate the labeled examples to calibrate
this classifier in the first place?"

**What this proves:** Recognizes that routing quality is bottlenecked by
classification accuracy, not by the routing mechanism itself.

---

### 5. (Senior) Design a cost-engineering plan for a customer-support chatbot that resends its full system prompt and full history on every turn, uses one frontier model for everything, and has no caching. Walk through your approach.

**Strong answer:** Start by measuring, not guessing — compute real
per-request cost from actual token counts for a representative sample of
requests, so you know which lever matters most before touching anything.
Then attack token waste directly: cache the static system-prompt prefix
with exact-match/prompt caching (safe, no accuracy trade-off), and add
context-window hygiene (trimming or summarizing old turns) so
conversation cost stops growing unbounded. Then look at routing: classify
which request types are genuinely simple lookups versus which need real
reasoning, and route the simple majority to a cheaper model, escalating
by default whenever the classifier is unsure. Consider semantic caching
last, and only with a deliberately chosen, tested threshold appropriate
to the domain's risk tolerance. Re-measure cost per request after each
change to confirm it actually helped, not just assume it did.

**Red flag:** Jumps straight to "switch to a cheaper model everywhere,"
trading cost for quality indiscriminately instead of applying the right
lever to the right part of the problem.

**Follow-up:** "Which of these levers would you implement first, and
why that one?"

**What this proves:** Can sequence multiple cost levers deliberately,
each targeted at a distinct mechanism, rather than reaching for one
blunt fix.

---

### 6. (Senior) A team's semantic cache has a 0.75 similarity threshold and is saving a lot of money. Should they be satisfied?

**Strong answer:** Not without knowing what's being traded for those
savings. A looser threshold captures more cost savings but also produces
more wrong-but-confident hits — the correct question isn't "how much are
we saving" alone, it's "what's our measured accuracy at this threshold,
and is that accuracy acceptable for this specific domain." A threshold
that's fine for a general FAQ bot could be genuinely dangerous for a
medical or legal use case, where a slightly-off cached answer is harmful,
not just occasionally inconvenient. The team needs their own measured
accuracy-versus-savings curve for their own domain, not a borrowed
default.

**Red flag:** Equates high savings with success, without asking what
accuracy cost produced those savings or whether that cost is acceptable
for the domain.

**Follow-up:** "How would you actually measure the accuracy cost of a
given threshold in production, without waiting for a customer complaint
to find out?"

**What this proves:** Treats the threshold as a measured trade-off
requiring domain-specific evidence, not a single tunable number with one
right answer.

---

### 7. (Architect) You're setting cost-engineering standards across an organization with dozens of LLM-powered features, from internal tools to regulated customer-facing products. What do you require?

**Strong answer:** Require per-request cost measurement, from real token
counts, for every feature before any cost-reduction work starts — no
guessing from a monthly bill. Require exact-match caching wherever a
static prefix or genuinely repeated request exists, since it's a safe,
close-to-free win. Require semantic caching to go through an explicit
domain-risk review before enabling it, with a documented, tested
similarity threshold per feature rather than one shared default across
every product. Require any routing system to be calibrated against real
labeled examples and to escalate by default under low confidence, never
silently guess. Require a cost regression check — comparing a change's
per-request cost against the prior known-good baseline — the same
baseline-comparison discipline this course's regression-testing chapter
established for quality, applied here to spend.

**Red flag:** Proposes a single blanket policy (e.g., "everyone uses the
cheapest model" or "enable semantic caching everywhere") instead of
requiring per-feature measurement and domain-appropriate judgment.

**Follow-up:** "How would you audit, org-wide, whether a team's caching
and routing decisions are actually calibrated, versus just assumed to
be safe?"

**What this proves:** Architect-level judgment — converts ad hoc cost
tuning into a governed, domain-aware, measured practice consistent
across very different products.

---

### 8. (Architect) A team proposes turning on semantic caching, with a loose threshold, for a feature that drafts explanations of medical lab results. How do you respond?

**Strong answer:** Push back specifically, not generally. The domain risk
here is exactly the failure mode this chapter names directly: a
wrong-but-confident cached answer in a medical context can be genuinely
harmful, and the failure is invisible — it returns looking like a normal,
correct response. Recommend against semantic caching for this specific
component (the result-explanation text), while pointing out that
exact-match caching of the genuinely static parts of the request (a
clinical glossary or disclaimer block that never changes) is still a
safe, real cost win with none of that risk. The right response isn't
"caching is bad here" — it's "this specific caching technique is wrong
for this specific request component, and a different one is still
available and still helps."

**Red flag:** Either approves the loose-threshold semantic cache without
raising the domain risk, or rejects all caching for the feature
indiscriminately without distinguishing the safe exact-match opportunity
still available.

**Follow-up:** "What would change your recommendation — is there a
similarity threshold tight enough that you'd reconsider, or is this
domain a hard no regardless of threshold?"

**What this proves:** Applies domain-risk judgment at the level of a
specific request component and a specific technique, not a blanket
policy for the whole feature.

---

## Strategy Tips

- Ground every answer in a specific mechanism this chapter teaches
  (token waste, exact-match versus semantic caching, classifier versus
  cascade routing, the "does this task need it" classification problem),
  not just the phrase "use a cheaper model" — interviewers probe past
  that phrase to "which lever, applied where, verified how?"
- For senior/architect questions, always name a concrete, measured
  trade-off (a similarity threshold's accuracy cost, a router's
  calibration data, a per-request cost measurement) rather than an
  abstract claim that "cost optimization is important."
- If you're new to engineering interviews: it's fine to think out loud by
  naming which of this chapter's three levers (tokens, caching, routing)
  a question is really asking about first, then reasoning from there.
