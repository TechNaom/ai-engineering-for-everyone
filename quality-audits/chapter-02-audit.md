# Chapter 2 Quality Audit: System Design for LLM-Powered Features

Self-audit, done honestly per the ecosystem's standing discipline: call
out real gaps, don't self-certify.

## Structural checklist

- [x] Hook grounded in a concrete, realistic production failure
      (Thornwell Brokerage's PortfolioPilot: a synchronous, un-streamed
      request path that broke under market-open load, a model asked to
      compute a customer's return instead of calling a deterministic
      tool, and a stale account snapshot cached at conversation start —
      three separate, individually-plausible design decisions, not an
      attack or a model bug). Genuinely different system shape from
      Chapter 1's internal, asynchronous ticket-triage assistant, per
      the task's explicit instruction: customer-facing, streaming,
      launch-day-volume.
- [x] Explicitly builds on, does not re-teach, Chapter 1's six-layer
      stack — stated directly in the "What Chapter 1 Already Gave You"
      section, with a one-paragraph recap and a pointer back rather than
      a re-derivation.
- [x] Teaches the request-path decision (sync/async/streaming) as a
      distinct, first design decision, with concrete cutoffs and
      trade-offs from a live-verified source, not an abstract taxonomy.
- [x] Teaches the deterministic/nondeterministic split as a working
      rule of thumb, applied to PortfolioPilot's actual subtasks in a
      worked table, directly explaining the hook's wrong-number failure.
- [x] Teaches the prompt-vs-RAG-vs-fine-tune-vs-agent architecture
      decision — a named course differentiator per the curriculum map's
      Learning Outcome 2 — as a decision procedure applied to
      PortfolioPilot (plain prompt + tool calling) and explicitly
      contrasted against a hypothetical RAG case (fund prospectus
      search) and a hypothetical agent case (autonomous rebalancing),
      not just four abstract definitions.
- [x] Failure-mode enumeration table (6 components/failure modes) and a
      six-layer stack-mapping table (Chapter 1's layers filled in
      forward, as design answers, not backward as a postmortem) —
      mirrors the structural pattern Chapter 1 used for its own
      Northfield walkthrough, applied in the opposite direction as the
      task required.
- [x] A repeatable, numbered six-step design-review method — the
      chapter's actual reusable skill, mirroring how
      `ai-security-for-everyone`'s Chapter 2 taught a repeatable
      attack-surface-enumeration method after its own Chapter 1 only
      demonstrated the concept once.
- [x] Builder thought-process box (problem, assumption, what actually
      distinguishes a well-designed feature, why it matters before
      Chapter 3, working definition).
- [x] Points-to-remember recap.
- [x] 8 exercises (5 production-gear: architecture decision,
      failure-mode matching, concurrency arithmetic, stack-layer
      mapping, design-review method ordering), with a real, runnable,
      automated grader in `exercises/starter.py` / `solution.py` —
      `solution.py` scores 29/29.
- [x] 8 practice scenarios (2 explicit judgment calls with no single
      obvious keyword — Oakstead Credit Union's streaming-by-default
      claim, Pinehaven Telecom's prioritization call — plus 2 marked
      production-gear), automated grader, `solution.py` scores 8/8.
- [x] 8 interview questions across all 4 levels (2 each), each with a
      strong answer, red flag, follow-up, and what it proves.
- [x] A real, gradeable project (not a preview placeholder) —
      **completing Module 1's L1 Guided project**, per the curriculum
      map's project ladder ("diagnose a given LLM feature's stack gaps
      and design a fix plan," ships after Ch. 2): Chapter 1's project
      did the diagnosis half (BillBuddy); this project does the design
      half, on a fourth fictional system (Amberlea Dental Group's
      SmileLine), with a structural self-check harness and a
      5-criterion/20-point `RUBRIC.md`. `solution.py` passes the
      self-check (7/7) and is argued to score 20/20 against the rubric.

## Fictional-org exclusion check, done explicitly

Per the task's instruction, checked against every org already used in
this repo (Chapter 1's lesson, exercises, and practice bank) and
`ai-security-for-everyone`'s quality-audit exclusion lists before
naming anything new:

- **Already used in this repo**: Northfield Logistics/Wayfinder,
  ClearDesk, BillBuddy/Alderwood Utilities, PulseNews, BrightPath
  Tutoring, Solstice Realty, Anchorline Insurance, Cedarview Bank,
  Harborline Freight, Meridian Health Records, Fernbrook Municipal
  Services.
- **Already used in `ai-security-for-everyone`** (grepped across its
  `quality-audits/*.md`): Waypoint/ReviewMate/AskHR, GreenCart/Aurora,
  ClaimsBot, MarketWatch, DocSummarizer, RecommendAI, OpsChat,
  VendorGate, LegalAssist, WarehouseBot, Meridian Home Warranty,
  Palisade Consumer Electronics, Cinderpeak Systems/Aegis Copilot,
  Grantham Municipal Services/CivicAssist, Fairmont Regional Airport
  Authority, Blackwood Actuarial Partners, Silvergate Credit Union,
  Northaven Utilities Cooperative, Castlebridge Legal Tech, Emberline
  Health Analytics, Duskwater Insurance Group, Fallowfield Robotics,
  Solstice Diagnostics/TriageAssist, Coppervale Underwriting/RiskPilot,
  Cardinal Peak Freight, Thistle & Vale Law, Brackenfield Analytics,
  Meridian Notes/Concierge, HelixCare Intake, Harbor Desk,
  PolicyPilot, TicketTriage, SummarizeBot, CodeReviewBot, QuickChat,
  PluginMarket, ResearchAssistant, InsightsRAG, FieldServiceBot.
- **New names used this chapter, confirmed against both lists above**:
  Thornwell Brokerage/PortfolioPilot (lesson), Dana (the engineer in
  the hook), Driftwood Grocers/SubSwap (exercises), Amberlea Dental
  Group/SmileLine (project), and the eight practice-bank orgs (Ashford
  Parcel, Bellwood Health Clinic, Cranmoor Legal Aid, Windmere Retail,
  Oakstead Credit Union, Pinehaven Telecom, Rosewick Manufacturing,
  Talbridge University).

## Source verification, done honestly

Every external source cited in `lesson.html` was fetched and read live
this session (not recalled from training data, not reused from Chapter
1's citation set without re-verifying):

| # | Source | Verified live this session |
|---|--------|------------------------------|
| 1 | OpenAI, Streaming API responses guide | HTTP 301 redirect from the old `platform.openai.com` URL to `developers.openai.com`, followed and confirmed live — the redirect itself is disclosed in the citation text, not silently followed and hidden |
| 2 | OpenAI, Function calling guide | Same redirect pattern, followed and confirmed live |
| 3 | Anthropic, "Building Effective Agents" | HTTP 200, confirmed — same URL Chapter 1 cited, re-verified live this session rather than assumed still valid, per this repo's own standing discipline in `AI_HANDOFF.md` |
| 4 | Glean, "RAG vs. fine-tuning" | HTTP 200, confirmed, loads cleanly |
| 5 | Deep Engineering, "Core Architectural Patterns for LLM System Design" | HTTP 200, confirmed — the single most load-bearing source this chapter, providing the concrete sync/async/streaming latency cutoffs and the fallback/circuit-breaker framing |
| 6 | FutureAGI, "LLM Deployment Best Practices in 2026" | HTTP 200, confirmed |

No citation this session hit a 403, an expired certificate, or a dead
domain (unlike Chapter 1's opsmeter.io finding) — the only wrinkle was
two OpenAI URLs having moved hosts (`platform.openai.com` →
`developers.openai.com`), which was followed and disclosed rather than
silently masked.

## Live-model-testing disclosure

Stated directly in `lesson.html`'s own "A Note on This Chapter's
Live-Testing Limitation" section, not just here: re-checked fresh this
session, `curl` against `GET /api/tags` responded normally (same
installed model, `llama3.2:latest`), while `POST /api/chat` again did
not return within an 18-second timeout — identical to Chapter 1's
finding and every sibling TechNaom course's independently reported
sandbox behavior. Chapter 2 has no load-bearing dependency on a live
model call (its hook, tables, and project are method and worked
reasoning, not a captured transcript), and the lesson says so
explicitly. This remains a real constraint for Chapters 5-7 (which
build a runnable eval harness) to re-check and disclose honestly when
their turn comes.

## Honest gaps and limitations

- **PortfolioPilot's example code and tool schemas are a realistic,
  carefully constructed illustration, not a captured transcript.**
  Consistent with the Ollama disclosure above, no code shown in
  `lesson.html` was executed against a live model this session. The
  request-path, determinism-split, and architecture-decision reasoning
  is method grounded in cited, live-fetched documentation (sources 1,
  2, and 5), not a claimed live output.
- **The practice bank's answer format is intentionally heterogeneous**
  (sync/async/streaming labels, code/model labels, architecture labels,
  yes/no judgment, a/b/c/d choices) rather than a single uniform target
  format the way Chapter 1's practice bank used stack-layer IDs
  throughout. This is a deliberate choice reflecting that Chapter 2
  teaches several distinct decision types (not one taxonomy the way
  Chapter 1's six layers were), not an inconsistency — each scenario's
  `score()` function is self-contained and independently verified to
  grade correctly.
- **The project's grading is necessarily structural, not semantic**,
  for the same reason Chapter 1's project was: the design task is
  intentionally open-ended (more than one defensible architecture for
  several of SmileLine's design questions), so `starter.py`'s
  self-check verifies completeness, valid-choice membership, and
  minimum substantiveness (character-length floors on justification
  fields) rather than judging design quality — `RUBRIC.md` requires
  human (or self-) judgment for that, exactly mirroring Chapter 1's own
  documented approach.
- **This chapter does not build a companion written exam or
  architecture-challenge assessment in `assessments/`.** Per the
  curriculum map, Module 1's assessment type is "concept +
  architecture-design exercise" — Chapter 1's project satisfied the
  "concept" half (diagnosis); this chapter's project satisfies the
  "architecture-design" half (a from-scratch design task), together
  completing Module 1's stated assessment shape. A separate, formal
  written exam artifact was not in this chapter's required deliverable
  list and was not built — flagged here as a scoping note, matching how
  Chapter 1's audit flagged the same gap for itself at the time.
- **Streaming's moderation trade-off is named but not built out.** The
  lesson cites OpenAI's own caution that streaming complicates content
  moderation and states the general mitigation direction (streaming-
  aware moderation or a short buffered head start), but does not design
  a full moderation pipeline — that depth is out of this chapter's
  scope (system design, not safety-specific content filtering, which
  `ai-security-for-everyone` and this course's later chapters own).

## Local validation run this session

```
bash scripts/local_check.sh
```

All 6 checks passed: required folders present; no placeholder text;
Python syntax clean; every `exercises/solution.py`,
`practice/solution.py`, and `project/solution.py` (Chapters 1 and 2
combined) ran to completion with a perfect score and no traceback; JS
syntax valid and every `chapters-data.js` path/examPath resolves; no
likely secrets found.

**Link check**: a standalone Python link-walker (same approach as
Chapter 1's own validation pass) scanned every real content HTML file
across the **whole site** (not just this chapter), excluding
`templates/`'s deliberately unresolved placeholder paths — **14 HTML
files, 160 internal href/src targets checked, 0 broken**.

## Overall assessment

Chapter 2 meets the ecosystem's chapter-completion bar and does the job
the task actually required: it builds on Chapter 1's six-layer stack as
a lens rather than re-teaching it, exercises the design method against
a genuinely different system shape (customer-facing, streaming,
launch-day volume vs. Chapter 1's internal, asynchronous batch job),
gives the prompt-vs-RAG-vs-fine-tune-vs-agent decision real, applied
depth rather than four abstract definitions, and ships the second half
of Module 1's real L1 project rather than a second, redundant diagnosis
task. Every citation was fetched and read live this session, including
two that had moved hosts since Chapter 1 was drafted — followed and
disclosed, not silently masked. The main honest limitation, consistent
with this repo's ongoing constraint, is that no code in this chapter
was exercised against a live model, stated directly in the lesson text
itself rather than left implicit.
