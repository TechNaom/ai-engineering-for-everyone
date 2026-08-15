# Chapter 4 Quality Audit: Structured Output and Tool-Calling Contracts

Self-audit, done honestly per the ecosystem's standing discipline: call
out real gaps, don't self-certify. Everything in this chapter —
`lesson.html`, `quiz.html`, `exercises/`, `practice/`, `project/`,
`interview-questions.md`/`.html`, the Module 2 combined written exam,
and this audit — was authored fresh this session, in one pass, unlike
Chapter 3 (which resumed a partially-built prior session).

## Structural checklist

- [x] Hook grounded in a concrete, realistic production failure
      (Gladstone Benefits' BenefitsBot: a tool schema correctly widened
      to allow `"domestic_partner"` as a dependent-relationship value,
      while the separately-owned HRIS ingestion code silently defaulted
      any value it didn't recognize to `"child"` instead of validating
      and rejecting it — a real compliance and coverage error for
      several employees). No attacker, no model bug — the model's
      output was schema-correct throughout; the gap was entirely on the
      unenforced downstream side of a contract that was never versioned
      or updated as one unit. This is a genuinely distinct failure shape
      from Chapters 1-3: Chapter 1's was a format/cost regression,
      Chapter 2's was a design/architecture bug, Chapter 3's was a
      process bug (no versioning, review, or coverage checking) —
      Gladstone's is a **contract-enforcement gap**: the change process
      could have been done correctly on the model side and the incident
      would still have happened, because the two sides of the contract
      never had a shared enforcement boundary.
- [x] Explicitly builds on, does not re-teach, Chapters 1-3 (Section 2
      states directly that this chapter assumes Chapter 3's
      change-management discipline as a working habit and spends its
      own depth on the shape of the output contract itself, quoting
      Chapter 3's own "Builder Thought Process" handoff line) and
      explicitly distinguishes itself from Module 3's evaluation-harness
      chapters (Section 2 states plainly that this chapter is about
      getting a single response's *shape* right and reliable at the
      call level, while Module 3 measures the *quality and correctness*
      of output over time, at scale — and that a response can be
      perfectly schema-valid and still be a bad answer, which is
      Module 3's job to catch, not this chapter's).
- [x] Teaches the core mental shift (an output contract is an API, not a
      hopeful string parse) with a real mechanism, not just an
      assertion — the `hris_ingest.py` code excerpt showing the actual
      silent-default bug line, and two independently verified
      production-engineering sources naming "treat LLM output as an
      untrusted API" and "grammar constraints ... do not remove the need
      for a validation boundary" as the concrete framing.
- [x] Teaches JSON schema design and strict mode with concrete,
      provider-sourced mechanics (both OpenAI's and Anthropic's
      documented `additionalProperties: false` / `required` rules, and
      Anthropic's two-part `output_config.format` vs. `strict: true`
      distinction), applied directly to a runnable-shaped
      `submit_enrollment_v2.json` schema fixing the hook's actual bug.
- [x] Teaches tool-calling contracts as a three-part shape
      (name/description/parameters) plus a five-step
      parse/validate/route/return/resubmit dispatcher sequence, sourced
      directly from OpenAI's function-calling guide, with a concrete
      `dispatcher.py` example that validates before, not after,
      execution.
- [x] Teaches the schema-valid-versus-correct distinction as this
      chapter's most load-bearing finding — grounded in OpenAI's own
      admission that "Structured Outputs can still contain mistakes"
      and two independently verified engineering write-ups on this exact
      gap — and names the two-layer validation model (schema validation
      vs. business-rule validation) as the structural fix.
- [x] Teaches malformed-output handling as bounded retry with real,
      specific validator feedback plus an explicit fallback (never a
      silent default), with a concrete, runnable-shaped
      `retry_with_feedback.py` example that explicitly returns an
      escalation path rather than accepting a best-guess value.
- [x] Teaches versioning the contract itself as a direct, explicit reuse
      of Chapter 3's discipline (never mutate live, name every real
      consumer, diff-review whether a change widens what's emitted
      without a matching downstream change, staged rollout) — the
      section that most concretely demonstrates "builds on Chapter 3"
      rather than just asserting it, per this chapter's own build
      instructions.
- [x] A repeatable, numbered six-step contract-design workflow — the
      chapter's actual reusable skill, mirroring Chapters 2 and 3's own
      numbered methods.
- [x] Builder thought-process box and points-to-remember recap, both
      present and chapter-specific (checked directly against Chapters
      1-3's versions — not copy-pasted with find-and-replace).
- [x] 8 exercises (5 production-gear: retry-budget arithmetic,
      contract-versioning decisions, validate-before-use judgment,
      method ordering, safeguard completeness check), on a fresh
      scenario (Thornbury Travel/TripCraft) distinct from the lesson's.
      Ran `exercises/solution.py` this session: **28/28**.
- [x] 8 practice scenarios (2 explicit judgment calls with no single
      obvious keyword — Colby Creek Software's "we're always
      strict-mode valid, so no more validation needed" claim, Fenwick
      Legal Services' "skip the retry-and-fallback path since failures
      are rare" claim — plus 2 marked production-gear), across 8 fresh
      fictional orgs. Ran `practice/solution.py` this session: **8/8**.
- [x] 8 interview questions across all 4 levels (2 each), grounded in
      Gladstone's actual incident mechanics (the silent-default bug, the
      unenforced strict mode, the un-versioned two-sided contract), each
      with a strong answer, red flag, follow-up, and what it proves.
- [x] A real, gradeable project (not a preview placeholder) — **Design
      and Version a Contract Change for ExpenseGuard** (Wrenfield Data
      Systems), a fourth distinct project shape after Chapter 1's
      diagnosis, Chapter 2's from-scratch design, and Chapter 3's
      prompt-change review: this one asks the learner to classify a
      genuinely new kind of field (a conditionally-required field a
      strict-mode schema's `required` array can't express on its own),
      identify a schema's real consumers as an architecture fact (not
      opinion), and plan business-rule validation and malformed-output
      handling for a schema change. Ran `project/solution.py` this
      session: **7/7** structural checks, argued to score 20/20 against
      `RUBRIC.md`.
- [x] **Module 2's combined written exam built this session** —
      `assessments/written-exams/module-2-prompt-versioning-and-contract-design-exam.md`
      + `.html`, per the curriculum map's stated Module 2 assessment
      ("prompt-versioning + contract-design exam") and the explicit gap
      Chapter 3's own audit flagged and deferred rather than silently
      dropped. Three parts (A: Chapter 3 material, B: Chapter 4
      material, C: integration questions spanning both), multiple choice
      plus short-answer/scenario questions, with a full, reasoned answer
      key.

## Fictional-org exclusion check, done explicitly

Checked against every org already used in this repo (Chapters 1-3) and
`ai-security-for-everyone`'s own exclusion lists, extending rather than
restarting the running check:

- **Already used in this repo (Chapters 1-3)**: Northfield Logistics/
  Wayfinder, ClearDesk, BillBuddy/Alderwood Utilities, PulseNews,
  BrightPath Tutoring, Solstice Realty, Anchorline Insurance, Cedarview
  Bank, Harborline Freight, Meridian Health Records, Fernbrook Municipal
  Services, Thornwell Brokerage/PortfolioPilot, Driftwood Grocers/
  SubSwap, Amberlea Dental Group/SmileLine, Ashford Parcel, Bellwood
  Health Clinic, Cranmoor Legal Aid, Windmere Retail, Oakstead Credit
  Union, Pinehaven Telecom, Rosewick Manufacturing, Talbridge
  University, Larkspur Outfitters/ReplyForge, Hollowridge Media/
  DraftDesk, Ferncroft Veterinary Clinics, Bramhall Home Services,
  Coldwater Kayak Co., Instep Footwear, Nettlewood Nonprofit Alliance,
  Sparrow Ridge Gaming, Vantage Point Automotive, Marrow & Finch Bakery
  Co., Hazelbourne Insurance Group/ClarityDraft.
- **Already used in `ai-security-for-everyone`**: Waypoint/ReviewMate/
  AskHR, GreenCart/Aurora, ClaimsBot, MarketWatch, DocSummarizer,
  RecommendAI, OpsChat, VendorGate, LegalAssist, WarehouseBot, Meridian
  Home Warranty, Palisade Consumer Electronics, Cinderpeak Systems/
  Aegis Copilot, Grantham Municipal Services/CivicAssist, Fairmont
  Regional Airport Authority, Blackwood Actuarial Partners, Silvergate
  Credit Union, Northaven Utilities Cooperative, Castlebridge Legal
  Tech, Emberline Health Analytics, Duskwater Insurance Group,
  Fallowfield Robotics, Solstice Diagnostics/TriageAssist, Coppervale
  Underwriting/RiskPilot, Cardinal Peak Freight, Thistle & Vale Law,
  Brackenfield Analytics, Meridian Notes/Concierge, HelixCare Intake,
  Harbor Desk, PolicyPilot, TicketTriage, SummarizeBot, CodeReviewBot,
  QuickChat, PluginMarket, ResearchAssistant, InsightsRAG,
  FieldServiceBot.
- **New names introduced this session, checked against both lists above
  and confirmed clean**: Gladstone Benefits/BenefitsBot (lesson);
  Thornbury Travel/TripCraft (exercises); Cattleman's Ridge Veterinary
  Supply, Ashgrove Property Management, Pinnacle Fitness Studios,
  Redshaw Auto Parts, Colby Creek Software, Fenwick Legal Services,
  Openfield Agriculture Co-op, Twin Rivers Grain Cooperative (practice
  bank, 8 orgs); Wrenfield Data Systems/ExpenseGuard (project); "Marcus"
  and "Contoso Support" (a generic example brand used only in the
  Module 2 written exam's A4 code snippet, not a course-specific
  fictional org).

## Source verification, done honestly

Every external source cited in `lesson.html` was fetched and read live
this session, none reused from a prior chapter's citation set:

| # | Source | Verified live this session |
|---|--------|------------------------------|
| 1 | Anthropic, "Structured outputs" | HTTP 200, confirmed. Direct source for the `output_config.format` vs. `strict: true` two-mechanism framing and the "Claude can generate malformed JSON... even with careful prompting" quote. |
| 2 | Anthropic, "Tool use with Claude" | HTTP 200, confirmed. Direct source for the tool_use/tool_result round trip and the "not guaranteed" caution about missing required parameters. |
| 3 | OpenAI, "Structured Outputs" | Original `platform.openai.com/docs/guides/structured-outputs` URL returned an HTTP 301 to `developers.openai.com/api/docs/guides/structured-outputs` this session — followed and confirmed live, the same host migration Chapter 2's audit already documented for other OpenAI URLs. Direct source for the strict-mode reliability guarantee and the "Structured Outputs can still contain mistakes" caution. |
| 4 | OpenAI, "Function calling" | Same host migration as source 3 (`platform.openai.com` &rarr; `developers.openai.com`), HTTP 301 followed and confirmed live. Direct source for the `additionalProperties: false`/`required` strict-mode rule and the five-step dispatcher sequence. |
| 5 | Rost Glukhov, "Your LLM JSON Is Valid — And Still Wrong" (Medium) | HTTP 200 to this session's fetch (no bot-gate encountered, unlike Chapter 3's PromptLayer/Medium source). Direct source for the "enforce shape, not correctness" framing and the retry-driven-by-real-validator-output guidance. |
| 6 | Digital Applied, "Structured Output That Holds: LLM JSON in Production" | HTTP 200, confirmed. Direct source for "grammar constraints remove one failure class; they do not remove the need for a validation boundary," the bounded-retry-with-validation-errors pattern, and the "versioned API surface" framing this chapter's Section 8 builds on. |

All 6 sources returned a clean live response this session — no 403s,
no dead links, unlike Chapter 3's disclosed PromptLayer/Medium
bot-protection finding. Two OpenAI URLs redirected to a new host (a
301, followed and confirmed, consistent with what Chapter 2's audit
already found for other OpenAI documentation pages) — disclosed here
rather than silently treated as identical URLs.

## Live-model-testing disclosure

Re-checked fresh this session, the same discipline as Chapters 1-3:
`curl` against Ollama's local OpenAI-compatible endpoint. `GET
/api/tags` responded normally (`llama3.2:latest` confirmed installed,
model card lists `tools` among its reported capabilities). `POST
/api/chat` was given an 18-second timeout via `curl -m 18` and did not
return before the timeout expired (`curl` exit code 28) — identical to
every prior chapter's finding in this sandbox. This is stated directly
in `lesson.html`'s own "A Note on This Chapter's Live-Testing
Limitation" section. Chapter 4's schema, dispatcher, and retry-pattern
code examples are realistic, carefully constructed illustrations of
documented provider mechanisms and independently reported production
failure patterns — not a transcript captured from a running model this
session, and this is disclosed plainly rather than implied otherwise.

## Honest gaps and limitations

- **The project's grading is necessarily structural plus one
  objectively-checkable architecture fact (consumer coverage), not
  fully semantic**, for the same reason Chapters 1-3's projects were —
  most of the response is intentionally open-ended, so `starter.py`'s
  self-check verifies completeness, valid-classification membership,
  and the one fact with a single correct answer, rather than judging
  prose quality. `RUBRIC.md` requires human (or self-) judgment for
  that, consistent with every prior chapter's approach.
- **The Module 2 written exam is self-graded, not machine-graded**,
  consistent with the `written-exam.template.html` pattern this course
  already established (an answer key in a collapsed `<details>` block,
  not an interactive auto-scorer). This matches the template's own
  design, not a shortcut taken for this chapter specifically.
- **This chapter's code examples (the strict-mode schema, the
  dispatcher, the retry-with-feedback pattern) are realistic,
  carefully constructed illustrations, not a captured transcript or a
  package that was actually pip-installed and executed against a live
  tool-calling model this session** — consistent with the Ollama
  disclosure above and stated directly in the lesson text. The
  `exercises/`, `practice/`, and `project/` Python files, by contrast,
  were run for real this session (see scores above) — they're scoring
  harnesses over structured reasoning, not simulated model calls, so
  Ollama's outage doesn't block them the same way it would a captured
  live-generation transcript.
- **Both Anthropic pages fetched this session reflect this session's
  live documentation snapshot** (e.g., naming `claude-opus-5` /
  `claude-sonnet-5` in code samples, and current per-model tool-use
  token-count tables) — a future session re-verifying these citations
  should expect the referenced model names and any version-specific
  numbers to have possibly moved on, the same "re-verify, don't assume"
  discipline this course applies to every citation, every session.

## Local validation run this session

```
bash scripts/local_check.sh
```

All 6 checks passed: required folders present; no placeholder text;
Python syntax clean; every `exercises/solution.py`, `practice/solution.py`,
and `project/solution.py` across all four built chapters ran to
completion with a perfect/passing score and no traceback; JS syntax
valid and every `chapters-data.js` path/examPath resolves (including
this chapter's newly added `path` and Module 2's newly added
`examPath`); no likely secrets found.

**Link check**: a standalone Python link-walker (same approach as
Chapters 1-3's own validation passes) scanned every real content HTML
file across the **whole site**, excluding `templates/`'s deliberately
unresolved placeholder paths — **27 HTML files, 316 internal href/src
targets checked, 0 broken.**

## Overall assessment

Chapter 4 meets the ecosystem's chapter-completion bar and completes
Module 2. Its central finding — that strict-mode schema enforcement
guarantees shape but not correctness, and that a contract is only as
safe as its least-updated consumer — is grounded in 6 sources verified
live this session (all 6 clean, no disclosed source-access issues this
time, unlike Chapter 3's PromptLayer 403), a fresh, honestly disclosed
Ollama re-check with the same persistent `/api/chat` timeout every
sibling chapter has independently found, a fictional-org set checked
against the full running exclusion list before use, every `solution.py`
scoring perfectly when run for real, and the Module 2 combined written
exam Chapter 3's own audit explicitly flagged as deferred rather than
dropped, now built.
