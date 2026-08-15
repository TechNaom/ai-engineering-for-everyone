# PROJECT_STATE.md — AI Engineering for Everyone

Last updated: 2026-08-15 (Discovery, curriculum map, repo scaffold, and
Chapters 1-2 complete — **Module 1, the Engineering Mental Model, is
fully shipped.** Stopped here per the ecosystem's one-chapter-at-a-time
discipline; see "Next Recommended Task" below for Chapter 3's build
notes.)

## Course Objective

Teach the production engineering discipline around building and
operating LLM-powered systems: the LLM engineering stack, system design
(including when to reach for RAG, fine-tuning, or an agent instead of a
plain prompt), prompt engineering as a versioned software artifact,
evaluation-driven development, cost/latency/reliability engineering,
deployment patterns, and observability — following the TechNaom master
course-building philosophy (layered depth, story-first, production-
grade, interview-ready, original content only).

## Architecture Decisions

- **Course size: 13 chapters** (focused-topic sizing, matching every
  other course in the ecosystem).
- **Positioning**: sits above and between `genai-for-everyone`
  (literacy), `rag-for-everyone`/`mcp-for-everyone` (architecture-
  specific depth), `ai-coding-agents-for-everyone` (one application
  category), and `ai-security-for-everyone` (security, assumes the
  system already works). Full reasoning and a cross-course overlap
  check in `docs/discovery-notes.md`.
- **Repo structure mirrors `ai-security-for-everyone`** (the most
  recently completed, most refined reference): static site,
  `chapters/chapter-XX-slug/`, `docs/curriculum/`, `templates/`,
  `assessments/`, `quality-audits/`, `codebase/`. Shared front-end
  assets and templates copied and rebranded
  (`AIEFE_MODULES`/`AIEFEProgress`/`aiefe-progress`), `.gitkeep` added
  to every not-yet-built chapter directory from day one (the bootstrap
  bug found in two prior sibling courses — empty dirs aren't tracked
  by git — is avoided from the start here).
- **Chapter file pattern**: the rich per-chapter structure (README.md
  in exercises/practice/project, `interview-questions.md`+`.html`,
  project `RUBRIC.md` for chapters shipping a real gradeable project)
  from Chapter 1 onward — the ecosystem's current default, not a later
  exception.
- **Model/API policy**: inherits `ai-coding-agents-for-everyone`'s and
  `ai-security-for-everyone`'s resolved policy directly — `openai`
  Python package pointed at Ollama's local OpenAI-compatible endpoint
  by default, zero cost/API key, documented hosted-provider-swap
  option. See `docs/course-architecture.md` for this course's specific
  addition: hosted-provider numbers matter here for cost/latency
  chapters (8-9) since local Ollama numbers aren't representative of
  production cost/latency.

## Completed

- [x] **Step 1: Discovery** — course vision, 4 personas, prerequisites,
      learning outcomes, 6-module/13-chapter structure, project ladder
      (L1-L4), capstone shape, differentiators, and an explicit,
      grep-verified cross-course overlap check against `genai-for-everyone`,
      `rag-for-everyone`, `mcp-for-everyone`, `ai-coding-agents-for-everyone`,
      and `ai-security-for-everyone`. Full reasoning in
      `docs/discovery-notes.md`.
- [x] **Step 2: Curriculum map** (`docs/curriculum/CURRICULUM_MAP.md`).
- [x] **Step 3: Repository architecture scaffolded** — 13 chapter
      directories (Chapter 1 fully built; Chapters 2-13 with `.gitkeep`
      from the start), `templates/` (rebranded, including
      `written-exam.template.html` from day one), shared `assets/`
      rebranded (`AIEFE_MODULES`, `AIEFEProgress`, `aiefe-progress`),
      CI (`.github/workflows/ci.yml`, `scripts/local_check.sh`) copied
      from `ai-security-for-everyone` and adapted, README, this file,
      AI_HANDOFF.md, CHANGELOG.md, CONTRIBUTING.md, LICENSE/LICENSE-CONTENT.
- [x] Homepage (`index.html`) and roadmap (`docs/curriculum/index.html`)
      built as part of the initial scaffold, showing Chapter 1 live and
      Chapters 2-13 as planned — not deferred.
- [x] **Ollama checked fresh this session**: `/api/tags` responded
      normally (`llama3.2:latest` installed); `/api/chat` did not
      return within an 18-second timeout on any attempt — the same
      persistent hang every sibling TechNaom course has independently
      reported in this sandbox. Disclosed directly in `lesson.html`,
      not just here. Chapter 1 has no load-bearing dependency on a live
      model call (deterministic hook and project); later chapters
      (5-7, which build a runnable eval harness) will need to re-check
      this before claiming any live output.
- [x] **Chapter 1 built and live — reference chapter**: "The LLM
      Engineering Stack." Hook: Northfield Logistics' Wayfinder, a
      freight-support triage assistant where a well-intentioned "sound
      warmer" prompt edit — shipped the same afternoon, untested against
      a representative sample, straight to 100% of traffic — broke a
      zero-tolerance JSON parser for a subset of tickets and roughly
      tripled a day's model spend, with no attacker and no model bug
      involved. Builds the six-layer LLM engineering stack (Prompt/
      Interface, Evaluation, Cost/Latency, Reliability, Deployment,
      Observability) as the course's core mental model, walks it against
      the hook end to end in a full diagnosis table, and states the
      course's positioning explicitly relative to every sibling course by
      name. Grounded in 6 real, live-verified sources (OpenAI's Prompt
      Engineering and Evals guides, Anthropic's "Building Effective
      Agents," Deepchecks on prompt-update production incidents, a
      third-party GPT-4.1 pricing aggregator, and WunderGraph on LLM cost
      spikes — the last one replacing an originally-cited opsmeter.io
      post whose TLS certificate was found expired during this chapter's
      own validation pass, caught and fixed, not silently left). 8
      exercises (5 production-gear: evaluation-fix identification, real
      cost-engineering arithmetic against cited pricing, reliability-
      control selection, deployment-rollout selection, observability-
      monitor design), 8 practice scenarios (2 explicit judgment calls, 2
      production-gear), 8 interview questions across all 4 levels, and a
      real, gradeable **L1 Guided project** (not a preview) — diagnosing
      a third fictional system (BillBuddy/Alderwood Utilities) end to
      end, with a structural self-check harness and a 5-criterion/
      20-point `RUBRIC.md`. Honest Ollama live-testing disclosure stated
      directly in the lesson text itself.
- [x] **Quality audit** (`quality-audits/chapter-01-audit.md`) — honest
      self-critique, names real gaps (structural-only project grading by
      necessity, third-party pricing source since OpenAI's own pricing
      page 403'd this session's fetch), and documents the citation issue
      found and fixed during validation.
- [x] **Chapter 2 built and live — "System Design for LLM-Powered
      Features," completing Module 1.** Hook: Thornwell Brokerage's
      "PortfolioPilot," a customer-facing streaming portfolio Q&A
      assistant — a genuinely different system shape from Chapter 1's
      internal, asynchronous ticket-triage assistant. An engineer's
      first design (synchronous, no streaming, no tool calling, the
      model asked to compute a customer's return itself from raw
      numbers) breaks under market-open load, goes stale mid-
      conversation, and reports a wrong regulated figure — three design
      bugs, no attacker, no model bug. Builds on Chapter 1's six-layer
      stack as a lens rather than re-teaching it, and teaches the
      chapter's real, reusable skill: a six-step design-review method
      (restate the job-to-be-done, choose the request path, split
      deterministic from nondeterministic subtasks, make the prompt-
      vs-RAG-vs-fine-tune-vs-agent architecture decision explicitly,
      enumerate failure modes per component, fill in all six stack
      layers with real design answers) — mirroring how
      `ai-security-for-everyone`'s Chapter 2 taught a repeatable attack-
      surface-enumeration method after its own Chapter 1 only
      demonstrated the concept once. Grounded in 6 real, live-verified
      sources this session (OpenAI's streaming and function-calling
      guides, Anthropic's "Building Effective Agents," Glean's
      RAG-vs-fine-tuning comparison, Deep Engineering's core LLM
      system-design patterns write-up, FutureAGI's 2026 LLM deployment
      checklist). 8 exercises (5 production-gear: architecture decision,
      failure-mode matching, concurrency arithmetic, stack-layer
      mapping, design-review method ordering) on a fresh scenario
      (Driftwood Grocers/SubSwap, a multi-step order-substitution
      workflow), 8 practice scenarios (2 judgment calls, 2 production-
      gear) across 8 fresh fictional orgs, 8 interview questions across
      all 4 levels, and a real, gradeable project that **completes
      Module 1's L1 Guided project** per the curriculum map's project
      ladder — Chapter 1's project diagnosed an existing system
      (BillBuddy); this one designs a new one from a business
      requirement (Amberlea Dental Group's SmileLine), with a
      structural self-check harness and a 5-criterion/20-point
      `RUBRIC.md`. Honest Ollama re-check disclosed directly in the
      lesson text — same result as Chapter 1 (`/api/tags` OK, `/api/chat`
      timed out).
- [x] **Quality audit** (`quality-audits/chapter-02-audit.md`) — honest
      self-critique, an explicit fictional-org exclusion check against
      this repo and `ai-security-for-everyone`'s own audit trail, and
      named gaps (structural-only project grading by necessity, no
      separate written-exam artifact, streaming's moderation trade-off
      named but not built out).
- [x] **Step 5: Validation** — `scripts/local_check.sh` passes all 6
      checks clean (folders, placeholder scan, Python syntax, every
      `solution.py` runs to completion with a perfect score, JS syntax +
      chapter-path validation, secret scan). A standalone link-walker
      checked **every real content HTML file across the whole site**
      (14 files, excluding `templates/`'s deliberately unresolved
      placeholder paths): **160 internal href/src targets, 0 broken.**

## Pending / Not Started

- [ ] **Chapters 3-13** — intentionally NOT built this session. This
      course builds one chapter at a time, validated before scaling —
      Module 1 (Chapters 1-2) is now complete; Chapter 3 ("Prompt
      Engineering as Software," starting Module 2) is the natural next
      chapter. See "Next Recommended Task" below for real build notes
      handed off from this session.
- [ ] Push to GitHub, create the repo, enable Pages — **not done**,
      deliberately, per the task's explicit instruction not to push or
      add a remote this session. Local commit only.

## Known Issues

- None blocking. One citation (opsmeter.io) was found stale (expired
  TLS certificate) during Chapter 1's own validation pass and was
  replaced with a freshly live-verified source — see
  `quality-audits/chapter-01-audit.md` for the full account. Chapter
  2's citation pass found no stale/broken sources, only two OpenAI URLs
  that had moved hosts (`platform.openai.com` → `developers.openai.com`,
  both HTTP 301s followed and disclosed in-text, not silently masked).
  All local checks pass as of this commit.

## Open Decisions

- **License**: MIT (code) + CC BY 4.0 (content), matching the rest of
  the ecosystem.
- **GitHub org/publish target**: `github.com/TechNaom/ai-engineering-for-everyone`,
  intended to match every sibling course's convention — **not created
  on GitHub yet**, and this session does not create it, per the task's
  explicit instruction; pending human review and confirmation.
- **13-chapter positioning and module/chapter breakdown**: proposed and
  documented in `docs/discovery-notes.md` and
  `docs/curriculum/CURRICULUM_MAP.md`. Module 1 (Chapters 1-2) is now
  fully built against that proposal with no positioning issues surfaced
  during the build — the prompt-vs-RAG-vs-fine-tune-vs-agent
  differentiator named in Discovery got real, applied depth in Chapter
  2, not just a mention. Chapters 3-13 remain to be built, one at a
  time.

## Design Standards

See `docs/course-architecture.md` for the full standard. Chapter
completion bar matches the rest of the ecosystem (8 exercises/8
practice scenarios/8 interview questions, tested code before writing).

## Next Recommended Task

**Build Chapter 3, "Prompt Engineering as Software"** — starts Module 2
(`docs/curriculum/CURRICULUM_MAP.md`, Chapters 3-4), the module
outcome is to "version and test a prompt like code; design a
structured-output/tool-calling contract a downstream system can rely
on," with a stated lab of templating and version-controlling a
production prompt. Real build notes from this session, so Chapter 3
doesn't re-derive or re-litigate what Chapter 2 already settled:

- **Don't re-teach the six-layer stack or the request-path/determinism/
  architecture-decision method** — Chapter 3 should assume a learner
  who's completed Module 1 already has all of that, the same way
  Chapter 2 assumed Chapter 1's stack rather than re-deriving it. Cite
  back to Chapter 1/2 by name where relevant, don't repeat the content.
- **Chapter 2 already sketched Layer 1 (Prompt/Interface) at the
  design level** — PortfolioPilot's lesson names "a versioned system
  prompt plus two strict-mode tool schemas" as its Layer 1 answer, but
  deliberately does not show what a real templated, versioned prompt
  artifact looks like, or a real review/diff workflow for one. That's
  explicitly left for Chapter 3 to build out in full (stated directly
  in Chapter 2's own "AI Engineering Builder Thought Process" section:
  "Chapter 3 takes the Prompt/Interface layer this chapter only
  sketched... and goes deep on turning it into an actual tested,
  versioned software artifact").
- **Tool/function calling has real depth already spent in Chapter 2** —
  the OpenAI function-calling guide (strict mode, schema adherence) was
  cited there for the deterministic/nondeterministic split. Chapter 4
  ("Structured Output and Tool-Calling Contracts") is the natural home
  for the next layer of depth on this (designing the actual contract
  shape, validation, and downstream reliability), not Chapter 3 — don't
  duplicate the strict-mode citation without adding genuinely new
  material.
- **New fictional org needed, distinct from every org used so far** —
  see `quality-audits/chapter-02-audit.md`'s exclusion-check section for
  the full running list across this repo and `ai-security-for-everyone`;
  extend that check rather than restarting it. As of this session:
  Northfield Logistics/Wayfinder, ClearDesk, BillBuddy/Alderwood
  Utilities, PulseNews, BrightPath Tutoring, Solstice Realty, Anchorline
  Insurance, Cedarview Bank, Harborline Freight, Meridian Health
  Records, Fernbrook Municipal Services (Chapter 1), plus Thornwell
  Brokerage/PortfolioPilot, Driftwood Grocers/SubSwap, Amberlea Dental
  Group/SmileLine, Ashford Parcel, Bellwood Health Clinic, Cranmoor
  Legal Aid, Windmere Retail, Oakstead Credit Union, Pinehaven Telecom,
  Rosewick Manufacturing, Talbridge University (Chapter 2) are all
  taken.
- **Re-verify every citation live, every session** — do not reuse
  Chapter 1's or Chapter 2's citations (even to the same real source,
  e.g. Anthropic's "Building Effective Agents") without re-fetching;
  Chapter 2 caught two OpenAI URLs that had moved hosts since Chapter 1
  was drafted, precisely by not assuming a prior fetch was still good.
- **Re-check Ollama fresh** — `curl http://localhost:11434/api/tags` and
  `/api/chat` both, disclose honestly whatever the result is. Two
  sessions in a row have found `/api/tags` OK and `/api/chat` hanging;
  don't assume a third will match without testing.
- Do not build Chapters 4-13 in the same pass — one chapter at a time,
  validated before scaling, is this course's own standing discipline,
  inherited from every sibling TechNaom course.
