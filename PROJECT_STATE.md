# PROJECT_STATE.md — AI Engineering for Everyone

Last updated: 2026-08-22 (Chapter 7, "Regression Testing LLM
Pipelines," complete — **completes Module 3 (Evaluation-Driven
Development)**. Module 1 and Module 2 were already fully shipped as of
2026-08-15; Chapters 5 and 6 shipped earlier the same day as this
update. Stopped here per the ecosystem's one-chapter-at-a-time
discipline; see "Next Recommended Task" below for Chapter 8's build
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

- [x] **Chapter 5 built and live — "Building an Evaluation Harness,"
      starting Module 3.** Hook: Sable Ridge Insurance's "ClaimScribe" —
      a prompt change shipped after a four-sample eyeball check regresses
      silently across the full claim distribution, caught only after
      real damage, because nobody had a golden set covering the actual
      case mix. Explicitly builds on, not repeats, Chapter 3's human-
      scale before/after check (which Chapter 3's own lesson already
      pointed forward to this chapter by name) and Chapter 4's
      schema-valid-vs-correct finding (this chapter measures whether the
      *content* inside an already-valid shape is actually good, at
      scale, over time). Teaches a curated golden set built from real
      production traffic covering the actual case distribution (not
      invented examples), deterministic vs. non-deterministic
      (LLM-as-judge) scoring, the smoke-test-vs-real-eval distinction, a
      swappable model-under-test interface vs. fixed harness
      infrastructure, golden-set versioning discipline, and persisted
      run history over time. 8 exercises (5 production-gear) on
      Copperfield Municipal Transit/RiderLine, `solution.py` scores
      28/28; 8 practice scenarios across 8 fresh orgs, `solution.py`
      scores 8/8; a real, gradeable project — building a golden-set
      harness for a third org, Cobalt Ridge Outdoor Gear/ReturnScout —
      `solution.py` passes 9/9 structural checks, argued 20/20 against
      `RUBRIC.md`. Grounded in 5 sources verified live this session
      (OpenAI's Evals guide — same host-move as every prior chapter
      found, followed and disclosed; Anthropic's "Define success
      criteria and build evaluations" doc; Langfuse's golden-dataset
      guide; and two independent LLM-eval-engineering write-ups),
      including one explicit disclosure worth carrying forward: OpenAI's
      Evals platform itself is slated for deprecation (read-only
      2026-10-31, shutdown 2026-11-30) per that page's own content —
      cited for its golden-set/scoring concepts, not as a tool
      recommendation, but worth naming honestly if a future chapter ever
      recommends it as a tool rather than a source.
- [x] **Step 5: Validation (through Chapter 5)** — `scripts/local_check.sh`
      passes all 6 checks clean.

- [x] **Chapter 6 built and live — "LLM-as-Judge and Human-in-the-Loop
      Evaluation," continuing Module 3.** Hook: Cascadeworks Software's
      "TicketRecap" — a correctly-built Chapter 5-style golden-set
      harness reports a perfect 1.0 score right after a prompt change,
      because the free-text summary field it was scoring had no
      scoring method at all, deterministic or otherwise, so the change's
      real degradation (summaries becoming terse, unhelpful boilerplate)
      was invisible to it. A genuinely different failure shape from
      Chapter 5's Sable Ridge hook (a coverage gap in a working
      measurement) — this one is a structural scoring gap. Explicitly
      resolves the exact gap Chapter 5's own lesson named and left open
      (the `check_summary_reads_naturally`-shaped field) by teaching
      anchored rubric design, judge-model choice (a model distinct from
      the generator, to avoid the most direct self-preference risk), all
      four documented judge failure modes (self-preference, position,
      verbosity, drift), calibrating a judge against real human labels
      with a stated trust bar, and a cost-aware human-in-the-loop
      sampling and escalation policy (priority triggers plus a random
      baseline backstop) for when a calibrated judge still isn't
      sufficient alone. Contrasts all four evaluation mechanisms this
      course now teaches (Chapter 3's before/after check, Chapter 5's
      deterministic harness, this chapter's judge, this chapter's
      human-in-the-loop review) at their real cost/scale trade-offs, per
      the explicit build instruction to contrast against Chapter 3, not
      just Chapter 5. 8 exercises (5 production-gear: judge calibration
      arithmetic, a trust-bar decision, human-review sampling
      arithmetic, escalation trigger classification, method ordering)
      on Alderbrook Restaurant Group/ReviewSense, `solution.py` scores
      21/21; 8 practice scenarios across 8 fresh orgs, `solution.py`
      scores 8/8; a real, gradeable project — calibrating a judge and
      designing human-in-the-loop review for a third org, Thornhollow
      Delivery Co-op/SupportScribe — `solution.py` passes 10/10
      structural checks, argued 20/20 against `RUBRIC.md`. Grounded in 6
      sources verified live this session (Deepchecks on judge
      calibration and bias; an arXiv paper on self-preference bias,
      whose PDF returned unparseable binary content on first fetch —
      its abstract page was fetched instead and returned clean text,
      disclosed rather than silently substituted; Confident AI and
      Braintrust on human-review sampling; Databricks on the HITL
      cost/latency trade-off; and AWS Bedrock's judge-evaluation
      architecture docs). Honest Ollama re-check disclosed directly in
      the lesson text — same result as every prior chapter (`/api/tags`
      OK, `/api/chat` timed out at 18s, `curl` exit code 28), with the
      lesson noting this matters even more for this chapter since a
      judge needs a real model call twice over.
- [x] **Registration gap found and fixed**: `assets/chapters-data.js`
      was missing a `path` entry for Chapter 5 entirely (Chapter 5 was
      built and live in the file system, but unreachable from the
      site's homepage, sidebar, or roadmap navigation). Fixed this
      session alongside registering Chapter 6, since shipping Chapter 6
      as reachable while leaving its own prerequisite unreachable would
      have been a worse navigation state, not a neutral one. Chapter 5's
      `lesson.html` content was not touched — only its registration
      entry in `chapters-data.js` and its roadmap card in
      `docs/curriculum/index.html` (previously "Chapter 5 — Soon" with
      no `href`). See `quality-audits/chapter-06-audit.md` for the full
      disclosure.
- [x] **Step 5: Validation (through Chapter 6)** — `scripts/local_check.sh`
      passes all 6 checks clean.
- [x] **Chapter 7 built and live — "Regression Testing LLM Pipelines,"
      completing Module 3.** Hook: Harrowgate Systems' "ReleaseNote" —
      a Chapter 5-style harness and a Chapter 6-style calibrated judge
      both did their jobs correctly, and a real 17-point regression
      still shipped, because the gate compared the judge's score
      against a fixed absolute floor (60/100, set a year earlier) rather
      than the field's actual prior baseline (88/100) — 71/100 cleared
      the floor and merged automatically. A third, distinct failure
      shape from Chapter 5's coverage gap and Chapter 6's structural
      scoring gap: this one is a comparison-target gap, not a
      measurement gap. Teaches the precise definition of a regression (a
      drop against the last known-good baseline, not any score below a
      fixed floor), why both absolute and relative thresholds matter for
      different reasons, per-field/per-category threshold design instead
      of one global number, a merge-blocking CI-for-prompts gate design
      that treats a deterministic regression as an automatic block and a
      judge-scored regression's block-vs-escalate decision based on the
      judge's own reported confidence, routing low-confidence judge
      regressions to Chapter 6's human-review policy rather than
      guessing, and baseline-update hygiene (update only on acceptance,
      never automatically). Closes Module 3's stated purpose ("catch
      regressions before users do") explicitly. 8 exercises (5
      production-gear: regression computation arithmetic, gate decision
      arithmetic, a baseline-update decision, field-threshold-type
      assignment, method ordering) on Vaultridge Bank/DisputeDraft,
      `solution.py` scores 24/24; 8 practice scenarios across 8 fresh
      orgs, `solution.py` scores 8/8; a real, gradeable project —
      designing a regression gate for a third org, Marlstone Logistics
      Network/DispatchBrief — `solution.py` passes 8/8 structural
      checks, argued 20/20 against `RUBRIC.md`. Grounded in 5 sources
      verified live this session (Openlayer on absolute-vs-relative
      thresholds; FutureAGI on the single-global-threshold failure mode
      and per-cohort deltas; Braintrust on judge-blocking and
      disagreement-routes-to-human framing; Inference.net on the
      CI-for-prompts pattern and baseline comparison; OpenAI's own
      developers.openai.com Evals docs, re-verified fresh for the
      platform's read-only/shutdown dates). One source (a Medium article
      on promptfoo-based CI testing) returned an HTTP 403 bot-gate and
      was correctly excluded rather than cited through a failed fetch —
      the same failure mode Chapter 3's audit first documented. Honest
      Ollama re-check disclosed directly in the lesson text — same
      result as every prior chapter (`/api/tags` OK, `/api/chat` timed
      out at 18s, `curl` exit code 28); disclosed as mattering less
      directly for this chapter since the gate's own logic operates on
      already-computed harness/judge scores, not a fresh live model
      call. Module 3's combined "build-and-run" assessment was
      evaluated and explicitly deferred this session (not built) — see
      `quality-audits/chapter-07-audit.md`'s "Module 3 assessment
      decision" section for the full reasoning (a genuinely new artifact
      shape this repo hasn't built tooling for yet, plus this session's
      own scope already being a complete one-chapter build).
- [x] **Registration verified, then extended**: Chapters 5 and 6's
      entries in `assets/chapters-data.js` and `docs/curriculum/index.html`
      were re-checked before Chapter 7's own entry was added, per this
      chapter's build brief — both confirmed intact with working
      `path`/`href` values, and the Chapter 5 `path` gap Chapter 6's
      session found and fixed was not reintroduced. Chapter 7 registered
      the same way immediately after. A separate, previously
      undiscovered staleness gap was also found and fixed this session:
      `index.html`'s hero-stats block and "All Chapters" intro paragraph
      still read "4 of 13 chapters live" / described only "Chapters
      1-4... live," stale since before Chapter 5 shipped. Updated to "7
      of 13" / "3 of 6 modules complete" and a corrected intro describing
      Chapters 1-7 as live and Module 3 as complete. See
      `quality-audits/chapter-07-audit.md` for the full disclosure.
- [x] **Step 5: Validation (through Chapter 7)** — `scripts/local_check.sh`
      passes all 6 checks clean.
- [x] **Chapter 8 built and live — "Cost Engineering: Tokens, Caching,
      and Model Routing," starting Module 4 (Production Engineering:
      Cost, Latency, Reliability).** A module boundary, not just a
      chapter boundary — Module 3 (Evaluation-Driven Development) is
      fully closed. Hook: Kettleford Analytics' "InsightLoop" — a
      dashboard chat assistant that answers every question correctly and
      still quadruples its bill, root-caused not to one bug but to three
      individually-reasonable decisions compounding: a 350-token system
      prompt resent uncached on every call, full conversation history
      resent on every turn (context growing faster than linearly), and
      every question — trivial lookup or genuinely hard — sent to the
      same frontier-tier model with no routing. A genuinely new
      production-failure shape from every Chapters 1-7 hook: a cost
      story, not a correctness story. Teaches what actually drives spend
      (token overhead, context growth, output verbosity) and per-request
      cost measurement instead of guessing from a monthly bill; exact-
      match caching (safe, textual-only) versus semantic caching (catches
      more, at a real, disclosed accuracy risk — a wrong hit returns with
      full confidence and no visible sign it's wrong); classifier-based
      versus cascade model routing, and an honest treatment of "deciding
      what a task needs" as a genuinely hard, unsolved classification
      problem rather than a solved one. Grounded in real, live-fetched
      pricing from both OpenAI and Anthropic (fetch date **2026-08-22**,
      disclosed directly in the lesson text and flagged prominently in
      this chapter's audit's source table, since provider pricing goes
      stale). 8 exercises (5 production-gear: request-cost, cache-
      savings, and routing-savings arithmetic against the live-fetched
      rates, threshold-strategy classification, method ordering) on
      Vesterly Mutual Insurance/ClaimLine, `solution.py` scores 20/20; 8
      practice scenarios across 8 fresh orgs, `solution.py` scores 8/8; a
      real, gradeable project — diagnosing and fixing a cost problem for
      a third org, Quorum Health Diagnostics Network/PanelBrief,
      including the harder judgment call of recognizing when building a
      router *wouldn't* help a workload whose traffic is already 100%
      one escalation category — `solution.py` passes 10/10 structural
      checks, argued 20/20 against `RUBRIC.md`. Grounded in 5 sources
      verified live this session (OpenAI's own current API pricing;
      Anthropic's own current pricing and prompt-caching multiplier
      table; OpenAI's prompt-caching guide; Portkey on semantic-cache
      threshold trade-offs; NeuralTrust on classifier-versus-cascade
      routing). Two guessed URLs (`martinfowler.com`, `together.ai`)
      returned HTTP 404 and were replaced with sources found via live
      search rather than left in as dead citations; one further URL
      (`openai.com/api/pricing/`) returned an HTTP 403 bot-gate, the same
      failure mode Chapter 3 first documented, and was replaced with the
      working `developers.openai.com/api/docs/pricing` mirror — all
      disclosed in `quality-audits/chapter-08-audit.md` rather than
      masked. Honest Ollama re-check disclosed directly in the lesson
      text — same result as every prior chapter (`/api/tags` OK,
      `/api/chat` timed out at 18s, `curl` exit code 28); this chapter
      used the tokenizer-library fallback the prior session's own build
      notes anticipated for exactly this outcome — every token count in
      the lesson was computed for real this session with `tiktoken`
      against fixed, disclosed prompt strings, cheaper and more honest
      than a fabricated cost simulation would have been, disclosed
      directly in the lesson text and in the audit. Module 4's own
      combined assessment was correctly NOT scoped or built this
      session, per the explicit instruction that it's a Chapter 10 (or
      later) decision.
- [x] **Step 5: Validation (through Chapter 8)** — `scripts/local_check.sh`
      passes all 6 checks clean.
- [x] **Chapter 9, "Latency Engineering: Streaming, Batching, and
      Parallelism," built fresh this session** — continues Module 4
      (not a module boundary), opening by naming cost (Chapter 8) and
      latency (this chapter) as separate, independently measurable
      failure axes rather than re-deriving Chapter 8's cost argument.
      Hook: Verdigris Health Systems' "TriagePath" — a telehealth intake
      tool where nurses' "it hangs" complaints during a surge were
      misdiagnosed as a concurrency problem (engineering added more
      server workers) when the real causes were a genuinely sequential
      three-step pipeline (extract symptoms, then classify urgency, then
      draft a summary — each step needing the previous step's real
      output, so no amount of added concurrency shortens one patient's
      own wait) plus a missing streaming layer (nothing shown until the
      entire pipeline and full summary finished). Teaches
      time-to-first-token versus time-to-last-token as two genuinely
      different, separately measurable numbers; what streaming fixes
      (perceived responsiveness) and doesn't (total generation time);
      the real throughput-versus-individual-wait trade-off in batching,
      distinguishing explicit asynchronous batch APIs from invisible
      serving-layer batching; and where a pipeline's own real data
      dependencies cap how much parallelism can help, regardless of
      available compute. **Got a real, live-measured time-to-first-token
      from Ollama this session — the first chapter in this course to do
      so** (`/api/chat` succeeded with a generous timeout, unlike every
      prior chapter's 18-second-timeout hang): a genuine cold-start
      result (57.195s to first token, confirmed by `load_duration` to be
      almost entirely model-load time) disclosed honestly alongside warm
      results (TTFT 0.516s-1.166s staying roughly flat across very
      different response lengths, while TTLT scaled directly with output
      length: 0.718s for 3 tokens, 20.306s for 175). A separate serial-
      vs-parallel benchmark (three independent calls) measured a real
      but modest gain (2.863s serial vs. 2.593s parallel), with
      individual call latencies increasing under shared load — disclosed
      honestly rather than reported as a bigger win than actually
      occurred. Eleven new fictional orgs (Verdigris Health Systems/
      TriagePath; Ondermoor Freight Exchange/LoadCast; eight practice-bank
      orgs; Girandole Regional EMS Network/DispatchAssist), all checked
      against the full exclusion list with zero collisions. Grounded in 7
      sources verified live this session (Anthropic's and OpenAI's own
      streaming docs; Anthropic's and OpenAI's own batch-API docs;
      DigitalOcean's LLM Inference Trilemma on the batching latency-
      throughput trade-off; Nielsen Norman Group's classic response-time
      thresholds; Zylos Research on parallelism data-dependency safety).
      One guessed-via-search URL (`hackernoon.com/the-compounding-
      latency-crisis-of-multi-step-ai-workflows`) returned an HTTP 403
      bot-gate and was replaced with the Zylos Research source, disclosed
      in `quality-audits/chapter-09-audit.md` rather than masked.
      Chapter 8's own registration (`assets/chapters-data.js`,
      `docs/curriculum/index.html`, `index.html`'s hero-stats/intro) was
      re-verified before Chapter 9's own entry was added; all were
      confirmed current, and `README.md` was confirmed to contain no
      stale chapter/module count references. Module 4's own combined
      assessment was correctly NOT scoped or built this session, per the
      explicit instruction that it's a Chapter 10 (or later) decision.
      `scripts/local_check.sh` passes all 6 checks clean through Chapter
      9. See `quality-audits/chapter-09-audit.md`.

## Pending / Not Started

- [ ] **Chapter 9 and beyond** — intentionally NOT built this session.
      This course builds one chapter at a time, validated before
      scaling — Chapter 8 (starting Module 4) is now complete; Chapter 9
      ("Latency Engineering: Streaming, Batching, and Parallelism")
      continues Module 4 and is the natural next chapter. See "Next
      Recommended Task" below.
- [ ] **Module 3's combined "build-and-run" assessment** — evaluated
      this session and explicitly deferred, not built. See
      `quality-audits/chapter-07-audit.md`'s "Module 3 assessment
      decision" section for the full reasoning and a concrete
      recommendation for the artifact shape the next session that picks
      this up should build.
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
  this time). Chapter 5's citation pass found all 5 sources clean (one
  host-move, same direction as before, disclosed). Chapter 6's citation
  pass found 6 of 6 sources readable and on-topic; one source's PDF
  fetch returned unparseable binary content, worked around by fetching
  the same paper's abstract page instead (disclosed in
  `quality-audits/chapter-06-audit.md`, a different failure mode than a
  dead or gated link). A separate, unrelated gap was also found and
  fixed in that same session: `assets/chapters-data.js` had never been
  given a `path` entry for Chapter 5, leaving it built but unreachable
  from site navigation since it shipped — fixed alongside Chapter 6's
  own registration, disclosed in that session's audit file. Chapter 7's
  citation pass found 5 of 5 cited sources clean (one known OpenAI
  host-move, same direction as Chapters 2/4/5, disclosed; one Medium
  source considered and correctly excluded after returning an HTTP 403
  bot-gate, the same failure mode Chapter 3 first documented, rather
  than being cited through a failed fetch). A separate, unrelated
  staleness gap was found and fixed this session: `index.html`'s own
  hero-stats block and "All Chapters" intro paragraph were stale since
  before Chapter 5 shipped (still reading "4 of 13 chapters live" and
  describing only Chapters 1-4 as live) — fixed alongside Chapter 7's
  own registration, disclosed in `quality-audits/chapter-07-audit.md`.
  Chapter 8's citation pass found all 5 cited sources clean on final
  fetch, after two guessed URLs (`martinfowler.com/articles/
  llm-model-routing.html`, `together.ai/blog/llm-caching`) returned HTTP
  404 and one URL (`openai.com/api/pricing/`) returned an HTTP 403
  bot-gate — all three replaced rather than cited through a failed
  fetch, disclosed in `quality-audits/chapter-08-audit.md`. No staleness
  gap was found this session in Chapters 5-7's registration or
  `index.html`'s hero-stats/intro copy — both were re-verified already
  current before Chapter 8's own entry was added, unlike the two prior
  sessions that each found and fixed a real gap. All local checks pass
  as of this commit.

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
  rather than overlapping it. **Module 3 (Chapters 5-7) is now fully
  built** — Chapter 5 (the harness), Chapter 6 (LLM-as-judge/
  human-in-the-loop), and Chapter 7 (regression testing/CI-for-prompts)
  all built with no positioning issues surfaced across any of the three
  builds; each chapter's own lesson explicitly named what the next
  chapter would own before that chapter existed, and each subsequent
  chapter confirmed rather than contradicted that forward pointer.
  **Module 4 (Chapters 8-10) is now two-thirds built** — Chapter 8 (cost
  engineering: tokens, caching, routing) and Chapter 9 (latency
  engineering: streaming, batching, parallelism) are both built with no
  positioning issues surfaced. Chapter 8 deliberately does not depend on
  Module 3's evaluation-harness content directly (a genuinely different
  subject), though it does note Chapter 7's baseline-comparison
  regression concept as optional, non-required context for a future
  cost-regression check. Chapter 9 continues Module 4 directly (not a
  module boundary) by naming cost and latency as separate, independently
  measurable failure axes rather than re-deriving Chapter 8's argument,
  and it names the same baseline-comparison regression concept as
  optional context for a future latency-regression check, mirroring
  Chapter 8's own forward-pointer rather than building it. Chapter 10
  remains, and will complete Module 4. Chapters 10-13 remain overall.

## Design Standards

See `docs/course-architecture.md` for the full standard. Chapter
completion bar matches the rest of the ecosystem (8 exercises/8
practice scenarios/8 interview questions, tested code before writing).

## Next Recommended Task

**Build Chapter 10, "Reliability Engineering: Retries, Fallbacks, and
Circuit Breakers"** — completes Module 4 (Production Engineering: Cost,
Latency, Reliability), per `docs/curriculum/CURRICULUM_MAP.md`. Module
4's stated purpose is "the non-functional engineering that separates a
demo from a production system"; its outcomes are "control cost via
tokens/caching/routing; control latency via streaming/batching/
parallelism; control reliability via retries/fallbacks/circuit
breakers," spread across Chapters 8, 9, and 10. Chapters 8 (cost) and 9
(latency) are now both built; Chapter 10 owns the final third:
retries (when and how to retry a failed model call — and when retrying
makes things worse), fallbacks (a secondary model or degraded response
path when the primary is unavailable), and circuit breakers (stopping
calls to a dependency that's already failing, instead of piling retries
onto an outage). Once Chapter 10 ships, Module 4's own combined
assessment ("applied cost/latency/reliability engineering exercise,"
per `CURRICULUM_MAP.md`) becomes evaluable for the first time, since it
spans all three of Module 4's chapters — the same point at which Module
3's combined assessment was finally evaluated (and explicitly deferred;
see `quality-audits/chapter-07-audit.md`'s "Module 3 assessment
decision" section) once Chapters 5-7 all existed. Chapter 10's own
session should make this decision (build it, defer it with reasoning, or
partially scope it) rather than automatically deferring again — check
what shape Module 3's deferred assessment recommendation took, since
Module 4's decision doesn't have to mirror it.

Real build notes from this session, so Chapter 10 doesn't re-derive or
re-litigate what Chapters 1-9 already settled:

- **Chapter 10 completes Module 4, so it can (and should) build on both
  Chapter 8 and Chapter 9 directly** — this is not a module boundary.
  Chapters 8 and 9 each taught a per-request *measurement* discipline
  (cost per request; TTFT/TTLT per request) as the antidote to guessing.
  Chapter 10's natural parallel is different in shape, worth naming
  rather than forcing: reliability isn't usually about measuring a
  single request more precisely — a single request either succeeds or
  it doesn't — it's about what a system *does* when a call fails, times
  out, or a dependency degrades. It's fair for Chapter 10 to open by
  naming this as a third, distinct axis (cost, latency, reliability, all
  independently measurable and independently failable — a system can be
  cheap, fast, *and* down), but don't force a contrast that doesn't fit
  the actual hook chosen.
- **Watch for the analogous trap this chapter's own subject invites**:
  retries interact with both cost (a retried call is a second billed
  call) and latency (a retry adds real wall-clock time, and a retry
  storm can make latency far worse than the original failure) — Chapters
  8 and 9's own material is directly relevant background here, unlike
  the module-boundary chapters. Don't let that turn Chapter 10 into "cost
  and latency engineering, part 3" — its own depth should stay on
  reliability specifically: what makes a failure retryable versus not
  (a transient network blip versus a malformed request that will fail
  identically every time), backoff strategy (why naive immediate retries
  make an overloaded dependency worse, not better), fallback design (a
  secondary model, a cached/degraded response, or a clear failure state —
  each with real trade-offs), and circuit-breaker mechanics (detecting a
  dependency is unhealthy and stopping calls to it for a cooldown period,
  instead of every caller independently retrying into the same outage).
  A brief, honest note about a technique's cost/latency side effects is
  fine and consistent with Chapter 9's own precedent for cost; rebuilding
  Chapters 8 or 9's whole argument under a new name is not.
- **New fictional org needed, distinct from every org used so far** —
  see `quality-audits/chapter-09-audit.md` for the full running list
  across this repo and `ai-security-for-everyone`; extend rather than
  restart it. Full list through Chapter 9 (77 orgs across this repo,
  plus `ai-security-for-everyone`'s own list) is reproduced in
  `quality-audits/chapter-09-audit.md`'s "Fictional-org exclusion check"
  section — read that section directly rather than this file, so the
  list doesn't have to be duplicated and kept in sync in two places.
  **Chapter 9 orgs, now also taken**: Verdigris Health Systems/
  TriagePath (lesson), Ondermoor Freight Exchange/LoadCast (exercises),
  Nightjar Community Radio, Quillstone Architecture Studio, Basilwood
  Drone Surveys, Larchmoor Craft Brewery, Vulpine Wildlife Sanctuary,
  Innisfree Boatyard, Halloway Waterworks Cooperative, Tanglewild Dry
  Cleaners (practice), Girandole Regional EMS Network/DispatchAssist
  (project).
- **Re-verify every citation live, every session** — do not reuse any
  prior chapter's citations without re-fetching, even to the same real
  source. Every chapter so far has caught at least one host-move,
  bot-gate, dead-URL, or unparseable-fetch issue — Chapter 9's own
  session hit one search-suggested URL (`hackernoon.com`) returning an
  HTTP 403 bot-gate, replaced with a working alternative — don't assume
  a tenth session's fetches will all come back clean without testing.
  Reliability engineering has strong, well-documented vendor material
  (exponential backoff with jitter, circuit-breaker state machines) —
  apply the same vendor-neutrality discipline Chapters 5-9 used, citing
  more than one provider's or framework's approach where practical
  rather than presenting one vendor's implementation as the general
  pattern.
- **Re-check Ollama fresh, and consider a different kind of live test
  than Chapters 1-9 used** — `curl http://localhost:11434/api/tags` and
  `/api/chat` both (bounded timeout, disclose honestly). Chapter 9's
  session got Ollama's `/api/chat` to respond for the first time in this
  course's history (after eight straight sessions finding it hang past
  an 18-second timeout), with a genuine, generous-timeout retry — don't
  assume a tenth session will replicate that any more than earlier
  sessions should have assumed the hang would continue forever. If it's
  reachable, Chapter 10's subject suggests a different kind of live test
  might be more directly relevant than a plain timed call: deliberately
  inducing a failure (an invalid model name, a malformed request, a
  very short timeout) and observing the *real* error behavior/response
  shape a retry-and-fallback strategy would actually need to handle —
  worth attempting for real rather than assumed, the same "test before
  writing" discipline every chapter has used for its own code examples.
- **Before registering Chapter 10 in `assets/chapters-data.js`,
  `docs/curriculum/index.html`, and `index.html`, double check Chapter
  9's entry is still correctly marked "Live" with a working `path`/
  `href`, and double check `index.html`'s hero-stats block and "All
  Chapters" intro paragraph are current** — this exact check has already
  found and fixed a real gap in three separate prior sessions (Chapter
  5's missing `path`, found during Chapter 6's session; `index.html`'s
  stale hero stats, found during Chapter 7's session) and found no
  staleness in two others (Chapters 8 and 9's own sessions each
  re-verified the prior chapter's registration and found it already
  correct) — don't treat two clean results in a row as proof a tenth
  session's gap can't exist; re-verify Chapter 9's own registration
  specifically, and check for any stale "N of 13 chapters" / "N of 6
  modules" references elsewhere in the repo (README.md, other docs)
  before assuming only `index.html` needed the fix.
- Do not build Chapters 11-13 in the same pass — one chapter at a time,
  validated before scaling, is this course's own standing discipline.
