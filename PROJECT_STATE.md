# PROJECT_STATE.md — AI Engineering for Everyone

Last updated: 2026-08-15 (Discovery, curriculum map, repo scaffold, and
Chapters 1-3 complete — **Module 1 (the Engineering Mental Model) is
fully shipped, and Chapter 3 (starting Module 2, Prompt Engineering as a
Software Discipline) is now live.** Stopped here per the ecosystem's
one-chapter-at-a-time discipline; see "Next Recommended Task" below for
Chapter 4's build notes, which complete Module 2.)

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
- [x] **Step 5: Validation (Chapters 1-2)** — `scripts/local_check.sh`
      passed all 6 checks clean. A standalone link-walker checked every
      real content HTML file across the whole site (14 files): 160
      internal href/src targets, 0 broken.
- [x] **Chapter 3 built and live — "Prompt Engineering as Software,"
      starting Module 2.** Resumed from an earlier, interrupted session:
      `lesson.html`, `quiz.html`, and `exercises/` were already complete
      on disk and were reviewed in full this session (not rewritten, no
      quality problem found) — this session built `practice/`
      (`README.md`, `index.html`, `solution.py`), a full `project/`
      from scratch (`README.md`, `RUBRIC.md`, `index.html`,
      `starter.py`, `solution.py` — did not exist before this session),
      `interview-questions.md` + `.html`, and the quality audit. Hook:
      Larkspur Outfitters' "ReplyForge" — a one-line base-tone edit
      shipped live with no version, no diff review, and a 2-of-4-
      category spot check, that silently softened a legally-required
      refund disclaimer in the untested category. A genuinely distinct
      failure shape from Chapters 1-2: a process bug, not a design bug
      or a format regression — the instruction and the model both
      behaved reasonably; what was missing was versioning, composition-
      coverage checking, and diff review. Teaches treating a prompt as a
      versioned software artifact, structured composition (base
      template + named, separately owned pieces) over one
      undifferentiated string, prompt/code separation, a human-scale
      before/after check (explicitly distinguished from Module 3's
      automated evaluation harness), diff review with a
      weakened-guardrail checklist, and a repeatable six-step
      prompt-change workflow. Exercises use Hollowridge Media/DraftDesk
      (8 tasks, 5 production-gear, `solution.py` scores 25/25); practice
      uses 8 fresh orgs (`solution.py` scores 8/8); the project uses a
      new org built this session, Hazelbourne Insurance Group/
      ClarityDraft — a third distinct project shape (version/test/review
      one specific proposed change end to end, `solution.py` passes
      7/7 structural checks, argued 20/20 against `RUBRIC.md`).
      Grounded in 6 sources re-verified live this session (5 clean HTTP
      200s; the PromptLayer/Medium source hit a bot-protection 403,
      disclosed honestly rather than silently treated as verified).
      Honest Ollama re-check disclosed directly in the lesson text —
      same result as Chapters 1-2 (`/api/tags` OK, `/api/chat` timed
      out at 18s, `curl` exit code 28).
- [x] **Quality audit** (`quality-audits/chapter-03-audit.md`) — honest
      self-critique that explicitly distinguishes reviewed pre-existing
      content from work built fresh this session, an explicit
      fictional-org exclusion check extending Chapters 1-2's list, and
      the disclosed source-4 bot-gate finding.
- [x] **Step 5: Validation (through Chapter 3)** — `scripts/local_check.sh`
      passes all 6 checks clean (folders, placeholder scan, Python
      syntax, every `solution.py` across Chapters 1-3 runs to completion
      with a perfect/passing score, JS syntax + chapter-path validation
      including Chapter 3's newly added `path`, secret scan). A
      standalone link-walker checked every real content HTML file
      across the whole site (20 files, excluding `templates/`'s
      deliberately unresolved placeholder paths): **231 internal
      href/src targets, 0 broken.**

## Pending / Not Started

- [ ] **Chapter 4 and beyond** — intentionally NOT built this session.
      This course builds one chapter at a time, validated before
      scaling — Chapter 3 (starting Module 2) is now complete; Chapter
      4 ("Structured Output and Tool-Calling Contracts," completing
      Module 2) is the natural next chapter. See "Next Recommended
      Task" below for real build notes handed off from this session.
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
  Chapter 3's citation pass found 5 of 6 sources clean; the PromptLayer/
  Medium source returned an HTTP 403 to `curl` (bot-protection gate, not
  a confirmed-dead source) — disclosed in
  `quality-audits/chapter-03-audit.md`, not replaced this session since
  it's a different failure mode than a genuinely dead source. All local
  checks pass as of this commit.

## Open Decisions

- **License**: MIT (code) + CC BY 4.0 (content), matching the rest of
  the ecosystem.
- **GitHub org/publish target**: `github.com/TechNaom/ai-engineering-for-everyone`,
  intended to match every sibling course's convention — **not created
  on GitHub yet**, and this session does not create it, per the task's
  explicit instruction; pending human review and confirmation.
- **13-chapter positioning and module/chapter breakdown**: proposed and
  documented in `docs/discovery-notes.md` and
  `docs/curriculum/CURRICULUM_MAP.md`. Module 1 (Chapters 1-2) is fully
  built with no positioning issues surfaced during the build. Chapter 3
  (starting Module 2) is now live and its positioning also checks out —
  it builds out Layer 1 depth Chapter 2 deliberately deferred, and
  explicitly scopes itself against Module 3's future evaluation-harness
  content rather than overlapping it. Chapter 4 (completing Module 2)
  and Chapters 5-13 remain to be built, one at a time.

## Design Standards

See `docs/course-architecture.md` for the full standard. Chapter
completion bar matches the rest of the ecosystem (8 exercises/8
practice scenarios/8 interview questions, tested code before writing).

## Next Recommended Task

**Build Chapter 4, "Structured Output and Tool-Calling Contracts"** —
completes Module 2 (`docs/curriculum/CURRICULUM_MAP.md`, Chapters 3-4).
The module outcome is to "version and test a prompt like code; design a
structured-output/tool-calling contract a downstream system can rely
on" — Chapter 3 delivered the first half in full; Chapter 4 owns the
second half entirely. Stated lab: "define and validate a
structured-output contract." Module assessment: "prompt-versioning +
contract-design exam" — a **combined, two-chapter assessment that only
makes sense once Chapter 4 exists**; Chapter 3 deliberately did not
build a standalone written-exam artifact for this reason (see
`quality-audits/chapter-03-audit.md`'s gaps section) — Chapter 4 should
either build the combined `assessments/written-exams/` artifact for
Module 2 or explicitly re-defer it with a stated reason, not silently
drop it.

Real build notes from this session, so Chapter 4 doesn't re-derive or
re-litigate what Chapters 1-3 already settled:

- **Don't re-teach the six-layer stack, the design-review method, or
  Chapter 3's prompt-change workflow (versioning, composition,
  before/after testing, diff review, staged rollout)** — Chapter 4
  should assume a learner who just finished Chapter 3 already has all
  of that as a working habit, applied to prose-shaped prompt content.
  Cite back to Chapter 3 by name where relevant (Chapter 3's own
  "Builder Thought Process" section already states this explicitly:
  "Chapter 4 assumes you already know how to change that artifact
  safely and spends its own depth on what the contract itself should
  look like").
- **Chapter 4's genuinely new material is the shape of the output
  contract itself**, not the change-management process around it: JSON
  schema / strict-mode design, what makes a contract "a downstream
  system can actually rely on" (validation before use, not just before
  the model responds; explicit handling of a malformed or
  schema-violating response; versioning the contract itself the same
  way Chapter 3 versions prompt text, since a contract is also a
  software artifact a downstream system depends on). Chapter 2 cited
  OpenAI's function-calling guide once, briefly, for the
  deterministic/nondeterministic split — Chapter 4 is where that gets
  real depth, not a second shallow mention.
- **Reuse Chapter 3's composition/versioning discipline as the
  mechanism for changing a contract**, don't re-invent a separate
  change-management story for contracts — a contract change (adding a
  field, tightening a type) should get the same version-name/commit-
  message/diff-review/staged-rollout treatment Chapter 3 built, applied
  to a schema instead of prose. This is the concrete way Chapter 4
  should show it "builds on" Chapter 3 rather than just asserting it in
  a recap paragraph.
- **New fictional org needed, distinct from every org used so far** —
  see `quality-audits/chapter-03-audit.md`'s exclusion-check section for
  the full running list across this repo and `ai-security-for-everyone`;
  extend that check rather than restarting it. As of this session, in
  this repo: Northfield Logistics/Wayfinder, ClearDesk, BillBuddy/
  Alderwood Utilities, PulseNews, BrightPath Tutoring, Solstice Realty,
  Anchorline Insurance, Cedarview Bank, Harborline Freight, Meridian
  Health Records, Fernbrook Municipal Services (Chapter 1); Thornwell
  Brokerage/PortfolioPilot, Driftwood Grocers/SubSwap, Amberlea Dental
  Group/SmileLine, Ashford Parcel, Bellwood Health Clinic, Cranmoor
  Legal Aid, Windmere Retail, Oakstead Credit Union, Pinehaven Telecom,
  Rosewick Manufacturing, Talbridge University (Chapter 2); Larkspur
  Outfitters/ReplyForge, Hollowridge Media/DraftDesk, Ferncroft
  Veterinary Clinics, Bramhall Home Services, Coldwater Kayak Co.,
  Instep Footwear, Nettlewood Nonprofit Alliance, Sparrow Ridge Gaming,
  Vantage Point Automotive, Marrow & Finch Bakery Co., Hazelbourne
  Insurance Group/ClarityDraft (Chapter 3) are all taken, plus the full
  `ai-security-for-everyone` list already carried forward in Chapters
  1-3's own audits.
- **Re-verify every citation live, every session** — do not reuse any
  prior chapter's citations without re-fetching, even to the same real
  source. Chapter 2 caught two OpenAI URLs that had moved hosts since
  Chapter 1; Chapter 3 caught a Medium/PromptLayer source returning a
  bot-protection 403 (disclosed, not silently treated as fine, and not
  swapped since a 403 isn't the same as a confirmed-dead source) —
  don't assume a fourth session's fetches will all come back clean
  without testing.
- **Re-check Ollama fresh** — `curl http://localhost:11434/api/tags` and
  `/api/chat` both (use a bounded timeout on `/api/chat`, e.g. `curl -m
  18`, and check the exit code — timeout is exit code 28), disclose
  honestly whatever the result is. Three sessions in a row have found
  `/api/tags` OK and `/api/chat` hanging; don't assume a fourth will
  match without testing.
- Do not build Chapters 5-13 in the same pass — one chapter at a time,
  validated before scaling, is this course's own standing discipline,
  inherited from every sibling TechNaom course.
