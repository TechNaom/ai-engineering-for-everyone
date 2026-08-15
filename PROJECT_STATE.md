# PROJECT_STATE.md — AI Engineering for Everyone

Last updated: 2026-08-15 (Discovery, curriculum map, repo scaffold, and
Chapters 1-4 complete — **Module 1 (the Engineering Mental Model) and
Module 2 (Prompt Engineering as a Software Discipline) are both fully
shipped**, including Module 2's combined written exam. Stopped here per
the ecosystem's one-chapter-at-a-time discipline; see "Next Recommended
Task" below for Chapter 5's build notes, which start Module 3.)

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
- [x] **Chapter 4 built and live — "Structured Output and Tool-Calling
      Contracts," completing Module 2.** Built fresh, in one pass, this
      session (unlike Chapter 3, which resumed a partially-built prior
      session). Hook: Gladstone Benefits' "BenefitsBot" — a tool schema
      correctly widened to allow a new `"domestic_partner"`
      dependent-relationship value, while the separately-owned HRIS
      ingestion code silently defaulted any value it didn't recognize to
      `"child"` instead of validating and rejecting it, incorrectly
      re-categorizing real employees' dependents for four weeks with no
      attacker and no model bug. A fourth, genuinely distinct failure
      shape from Chapters 1-3: not a format/cost regression (Ch1), not a
      design bug (Ch2), not a change-process bug (Ch3) — a
      **contract-enforcement gap**, where the model-facing side of the
      change was arguably versioned and correct throughout, and the
      incident still happened because the two sides of the contract had
      no shared enforcement boundary. Explicitly builds on, not repeats,
      Chapter 3's change-management discipline (Section 8 reuses it
      directly, applied to a schema instead of prose) and explicitly
      scopes itself against Module 3's future evaluation-harness content
      (this chapter gets a single response's *shape* right at the call
      level; Module 3 measures output *quality/correctness* at scale —
      a response can be perfectly schema-valid and still be a bad
      answer, which is Module 3's job, not this chapter's). Teaches
      JSON schema design and strict mode (`additionalProperties: false`,
      every field in `required`), tool-calling contracts (the
      name/description/parameters shape plus a five-step
      parse-validate-route-return-resubmit dispatcher), the
      schema-valid-versus-correct distinction as its most load-bearing
      finding (this chapter's central new-material contribution),
      malformed-output handling as bounded retry-with-real-feedback plus
      an explicit fallback, and versioning the contract itself as a
      direct reuse of Chapter 3's discipline. 8 exercises (5
      production-gear: retry-budget arithmetic, contract-versioning
      decisions, validate-before-use judgment, method ordering,
      safeguard completeness check) on Thornbury Travel/TripCraft,
      `solution.py` scores 28/28; 8 practice scenarios across 8 fresh
      orgs (2 judgment calls, 2 production-gear), `solution.py` scores
      8/8; a real, gradeable project — **Design and Version a Contract
      Change for ExpenseGuard** (Wrenfield Data Systems) — a fourth
      distinct project shape (classify a conditionally-required field a
      strict-mode schema can't express alone; identify a schema's real
      consumers as an architecture fact; plan business-rule validation
      and malformed-output handling for a schema change), `solution.py`
      passes 7/7 structural checks, argued 20/20 against `RUBRIC.md`.
      Grounded in 6 sources verified live this session (Anthropic's
      structured-outputs and tool-use docs, OpenAI's structured-outputs
      and function-calling guides — both OpenAI URLs redirected to a new
      host, HTTP 301, followed and confirmed, consistent with Chapter
      2's earlier finding — and two independently verified production-
      engineering write-ups on the schema-valid-versus-correct gap); all
      6 returned a clean live response this session, no disclosed
      access issues. Honest Ollama re-check disclosed directly in the
      lesson text — same result as every prior chapter (`/api/tags` OK,
      `/api/chat` timed out at 18s, `curl` exit code 28).
- [x] **Module 2's combined written exam built this session** —
      `assessments/written-exams/module-2-prompt-versioning-and-contract-design-exam.md`
      + `.html`, per the curriculum map's stated Module 2 assessment
      ("prompt-versioning + contract-design exam") and the gap Chapter
      3's own audit explicitly flagged as deferred, not silently
      dropped, until Chapter 4 existed. Three parts (Chapter 3 material,
      Chapter 4 material, integration questions spanning both), with a
      full, reasoned answer key.
- [x] **Quality audit** (`quality-audits/chapter-04-audit.md`) — honest
      self-critique, an explicit fictional-org exclusion check extending
      Chapters 1-3's list, and a source-verification table showing all 6
      sources verified live and clean this session.
- [x] **Step 5: Validation (through Chapter 4)** — `scripts/local_check.sh`
      passes all 6 checks clean (folders, placeholder scan, Python
      syntax, every `solution.py` across Chapters 1-4 runs to completion
      with a perfect/passing score, JS syntax + chapter-path validation
      including Chapter 4's newly added `path` and Module 2's newly
      added `examPath`, secret scan). A standalone link-walker checked
      every real content HTML file across the whole site (27 files,
      excluding `templates/`'s deliberately unresolved placeholder
      paths): **316 internal href/src targets, 0 broken.**

## Pending / Not Started

- [ ] **Chapter 5 and beyond** — intentionally NOT built this session.
      This course builds one chapter at a time, validated before
      scaling — Chapter 4 (completing Module 2) is now complete; Chapter
      5 ("Building an Evaluation Harness," starting Module 3) is the
      natural next chapter. See "Next Recommended Task" below for real
      build notes handed off from this session.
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
  it's a different failure mode than a genuinely dead source. Chapter
  4's citation pass found all 6 sources clean (the same two OpenAI URLs
  moved hosts again, in the same direction Chapter 2 already found —
  followed and disclosed, not masked; no bot-gate or dead-link issues
  this time). All local checks pass as of this commit.

## Open Decisions

- **License**: MIT (code) + CC BY 4.0 (content), matching the rest of
  the ecosystem.
- **GitHub org/publish target**: `github.com/TechNaom/ai-engineering-for-everyone`,
  intended to match every sibling course's convention — **not created
  on GitHub yet**, and this session does not create it, per the task's
  explicit instruction; pending human review and confirmation.
- **13-chapter positioning and module/chapter breakdown**: proposed and
  documented in `docs/discovery-notes.md` and
  `docs/curriculum/CURRICULUM_MAP.md`. Module 1 (Chapters 1-2) and
  Module 2 (Chapters 3-4, plus its combined written exam) are both
  fully built with no positioning issues surfaced during either build —
  Chapter 4 builds out the output-contract depth Chapter 2 deliberately
  deferred and Chapter 3 explicitly pointed forward to, and explicitly
  scopes itself against Module 3's future evaluation-harness content
  rather than overlapping it. Chapters 5-13 remain to be built, one at
  a time.

## Design Standards

See `docs/course-architecture.md` for the full standard. Chapter
completion bar matches the rest of the ecosystem (8 exercises/8
practice scenarios/8 interview questions, tested code before writing).

## Next Recommended Task

**Build Chapter 5, "Building an Evaluation Harness"** — starts Module 3
(`docs/curriculum/CURRICULUM_MAP.md`, Chapters 5-7). Module 3's purpose:
"catch regressions before users do — the discipline most LLM tutorials
skip entirely." Outcomes: "build a golden-set evaluation harness; use
LLM-as-judge and human-in-the-loop review appropriately; wire evaluation
into a regression-testing (CI-for-prompts) process." Chapter 5 owns the
first outcome (the harness itself); Chapter 6 owns LLM-as-judge/human-
in-the-loop; Chapter 7 owns regression testing/CI-for-prompts. Stated
lab for Module 3: "build a real evaluation harness against a golden
set; catch a planted regression with it." Module assessment:
"build-and-run an evaluation harness against a provided pipeline" — a
real, hands-on module assessment, not a written exam like Module 2's,
and it likely only makes full sense once Chapter 7's regression-testing
material exists, the same two/three-chapter-assessment shape Module 1
and Module 2 both had — Chapter 5 should either scope a
chapter-appropriate slice of it or explicitly defer the full combined
version with a stated reason, the same honest-deferral discipline
Chapter 3's audit modeled for Module 2's exam.

Real build notes from this session, so Chapter 5 doesn't re-derive or
re-litigate what Chapters 1-4 already settled:

- **Don't re-teach the six-layer stack (Ch1), the design-review method
  (Ch2), Chapter 3's prompt-change workflow, or Chapter 4's
  contract-design workflow** — Chapter 5 should assume a learner who
  just finished Chapter 4 already treats a prompt as versioned software
  and a structured-output/tool-calling contract as an enforced API, both
  as working habits. Cite back to Chapter 3 and Chapter 4 by name where
  relevant.
- **Chapter 3 already explicitly named the handoff to Chapter 5** — its
  lesson states directly: "If Chapter 5 sounds like it's teaching the
  same thing [as Chapter 3's before/after check], it isn't — it's
  teaching what happens after this chapter's discipline is already in
  place and a team wants that check automated, scaled, and enforced."
  Chapter 5's genuinely new material is exactly that: a golden set *at
  scale* (dozens/hundreds of cases, not Chapter 3's handful), real
  metrics instead of a human eyeballing four rows, and the beginning of
  CI-for-prompts (Chapter 7 finishes that part). Don't rebuild Chapter
  3's small, human-scale before/after check under a new name — build
  the automated, scaled version Chapter 3 pointed at.
- **Chapter 4 is also directly relevant groundwork, not just Chapter
  3**: Chapter 4's core finding was that schema-valid output can still
  be wrong (semantically incorrect) — that's precisely the gap an
  evaluation harness exists to catch at scale. Chapter 5 should state
  this connection explicitly: Chapter 4 gets a single response's *shape*
  reliable; Chapter 5 measures whether the *content* inside that shape
  is actually good, across many examples, over time. This is the same
  shape-vs-quality boundary Chapter 4's own lesson already drew when
  distinguishing itself from Module 3 — Chapter 5 should refer back to
  that framing by name rather than re-deriving it.
- **New fictional org needed, distinct from every org used so far** —
  see `quality-audits/chapter-04-audit.md`'s exclusion-check section for
  the full running list across this repo and `ai-security-for-everyone`;
  extend that check rather than restarting it. As of this session, in
  this repo (beyond the full `ai-security-for-everyone` list already
  carried forward in every prior audit): Northfield Logistics/Wayfinder,
  ClearDesk, BillBuddy/Alderwood Utilities, PulseNews, BrightPath
  Tutoring, Solstice Realty, Anchorline Insurance, Cedarview Bank,
  Harborline Freight, Meridian Health Records, Fernbrook Municipal
  Services (Chapter 1); Thornwell Brokerage/PortfolioPilot, Driftwood
  Grocers/SubSwap, Amberlea Dental Group/SmileLine, Ashford Parcel,
  Bellwood Health Clinic, Cranmoor Legal Aid, Windmere Retail, Oakstead
  Credit Union, Pinehaven Telecom, Rosewick Manufacturing, Talbridge
  University (Chapter 2); Larkspur Outfitters/ReplyForge, Hollowridge
  Media/DraftDesk, Ferncroft Veterinary Clinics, Bramhall Home Services,
  Coldwater Kayak Co., Instep Footwear, Nettlewood Nonprofit Alliance,
  Sparrow Ridge Gaming, Vantage Point Automotive, Marrow & Finch Bakery
  Co., Hazelbourne Insurance Group/ClarityDraft (Chapter 3); Gladstone
  Benefits/BenefitsBot, Thornbury Travel/TripCraft, Cattleman's Ridge
  Veterinary Supply, Ashgrove Property Management, Pinnacle Fitness
  Studios, Redshaw Auto Parts, Colby Creek Software, Fenwick Legal
  Services, Openfield Agriculture Co-op, Twin Rivers Grain Cooperative,
  Wrenfield Data Systems/ExpenseGuard (Chapter 4) are all taken.
- **Re-verify every citation live, every session** — do not reuse any
  prior chapter's citations without re-fetching, even to the same real
  source. Chapter 2 caught two OpenAI URLs that had moved hosts since
  Chapter 1; Chapter 3 caught a Medium/PromptLayer source returning a
  bot-protection 403; Chapter 4 caught the same two OpenAI URLs moved
  again (followed and disclosed, no other issues found; all 6 sources
  clean) — don't assume a fifth session's fetches will all come back
  clean without testing.
- **Re-check Ollama fresh** — `curl http://localhost:11434/api/tags` and
  `/api/chat` both (use a bounded timeout on `/api/chat`, e.g. `curl -m
  18`, and check the exit code — timeout is exit code 28), disclose
  honestly whatever the result is. Four sessions in a row have found
  `/api/tags` OK and `/api/chat` hanging; don't assume a fifth will
  match without testing. **This matters more for Chapter 5 than for any
  prior chapter** — Chapters 1-4 had no load-bearing dependency on a
  live model call (each disclosed this explicitly), but Chapter 5
  builds a real evaluation harness, which needs actual model output to
  evaluate. If `/api/chat` is still down, Chapter 5 needs an honest,
  explicit plan for how it demonstrates a working harness anyway (e.g.,
  a harness that's fully real and runnable but is validated against a
  fixture/golden set of pre-recorded outputs rather than a live call,
  disclosed plainly as exactly that) — don't fabricate or imply a live
  run that didn't happen.
- Do not build Chapters 6-13 in the same pass — one chapter at a time,
  validated before scaling, is this course's own standing discipline,
  inherited from every sibling TechNaom course.
