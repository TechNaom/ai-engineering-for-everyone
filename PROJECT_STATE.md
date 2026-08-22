# PROJECT_STATE.md — AI Engineering for Everyone

Last updated: 2026-08-22 (Chapter 11, "Deployment Patterns for LLM
Applications," complete — **starts Module 5 (Shipping and Operating LLM
Systems)**, a genuine module boundary following the fully-shipped Module
4 (Chapters 8-10, Production Engineering: Cost, Latency, Reliability).
Stopped here per the ecosystem's one-chapter-at-a-time discipline; see
"Next Recommended Task" below for Chapter 12's build notes.)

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
- [x] **Chapter 10, "Reliability Engineering: Retries, Fallbacks, and
      Circuit Breakers," built fresh this session — completes Module 4**
      (Production Engineering: Cost, Latency, Reliability). Continues
      Module 4 directly rather than a module boundary: opens by naming
      reliability as a third, differently-shaped axis from Chapters 8's
      cost and 9's latency (not a per-request measurement, but what a
      system does when some of its requests fail — a system can be
      cheap, fast, and down, all at once). Hook: Pikeman Freight
      Underwriters' "BindLine" — a live-call insurance-binder drafting
      tool whose retry logic (retry every failure five times,
      immediately, no delay) turned a real but brief provider-side
      partial degradation (~15% error rate, substantially recovered
      within ~8 minutes per the provider's own status history) into a
      much longer visible outage (over 40 minutes) for Pikeman's ~40
      concurrent broker sessions, because immediate uncoordinated
      retries compounded the provider's own overload and no shared
      circuit breaker ever stopped any of the 40 sessions from
      independently retrying into the same ongoing incident — plus a
      real, separate waste (a deterministic malformed-request failure
      retried five times for no possible benefit). Teaches the
      retryable-vs-not classification (transient failures worth a second
      attempt versus deterministic failures that fail identically every
      time); exponential backoff with jitter and why naive immediate
      retries make an overloaded dependency worse, not better; fallback
      design (a secondary model, a cached/degraded response, or a clear
      failure state, each with a real, disclosed trade-off, each
      requiring honest labeling so a caller can tell a fallback response
      from a primary one); and circuit-breaker mechanics (the
      Closed/Open/Half-Open state machine giving many independent
      callers shared awareness that a dependency is already unhealthy).
      All three core code examples (retry-with-backoff,
      fallback-selection, circuit-breaker state machine) were written as
      real, dependency-free Python and exercised against multiple real
      test scenarios each before being written into the lesson — full
      results disclosed in-lesson and in the audit. **Ran a genuinely
      different kind of live Ollama test than any prior chapter, per
      this chapter's own subject**: deliberately induced two real
      deterministic failures (invalid model name: HTTP 404 in 0.014s;
      malformed request body: HTTP 400 in under 0.001s) plus one
      genuinely variable transient-shaped case (a valid request that
      timed out at 0.05s/0.5s/15s/90s across a first process, then
      succeeded at 74.061s in a later process — `load_duration` showing
      70.958s of that as a cold model reload — followed by a 1.988s warm
      call), disclosed honestly as this session's real experience rather
      than smoothed into one number. Twelve new fictional orgs (Pikeman
      Freight Underwriters/BindLine; Loxley Community Bank/LedgerAssist;
      eight practice-bank orgs; Corrigan Steelworks/LineWatch; Pellham
      Shipping/RouteBrief for the Module 4 assessment), all checked
      against the full exclusion list with zero collisions. Grounded in
      6 sources verified live this session, deliberately vendor-neutral
      (Anthropic's and OpenAI's own error docs for retryable
      classification; Google Cloud's retry-strategy doc and Google's own
      SRE book for backoff-with-jitter and the retry-storm mechanism;
      Martin Fowler's original circuit-breaker description paired with
      Microsoft's Azure Architecture Center reference implementation for
      the state-machine mechanics). One attempted source (AWS's
      "Timeouts, Retries, and Backoff with Jitter," a JS-rendered page
      the fetch tool couldn't extract readable text from) was replaced
      with the Google SRE book chapter, disclosed in
      `quality-audits/chapter-10-audit.md` rather than masked. **Made the
      real Module 4 combined-assessment decision this session**: built a
      real but deliberately smaller-than-a-chapter artifact
      (`assessments/module-assessments/module-4-cost-latency-
      reliability-engineering-exercise/`) reusing Chapters 8, 9, and 10's
      own real decision functions on one new fictional system (Pellham
      Shipping/RouteBrief) plus one genuinely new cross-axis
      prioritization task, rather than deferring outright (the shape is
      not novel, unlike Module 3's) or building a full second chapter
      project (which would duplicate rather than test synthesis) — full
      reasoning in `quality-audits/chapter-10-audit.md`'s "Module 4
      combined-assessment decision" section. Two real, previously
      undetected staleness gaps were found and fixed this session:
      `docs/curriculum/index.html`'s own `<p class="lede">` summary
      paragraph (still describing Module 4 as "started with Chapter 8's
      cost engineering," not updated for Chapter 9) and `README.md`'s
      "Current status" section (still reading "Chapter 1... is live"
      since before Module 1 was even completed) — both fixed alongside
      Chapter 10's own registration, disclosed in
      `quality-audits/chapter-10-audit.md`. `scripts/local_check.sh`
      passes all 6 checks clean through Chapter 10. See
      `quality-audits/chapter-10-audit.md`.
- [x] **Chapter 11, "Deployment Patterns for LLM Applications," built
      fresh this session — starts Module 5 (Shipping and Operating LLM
      Systems)**, a genuine module boundary, not a continuation of Module
      4: opens by naming how a *change* reaches production as a
      genuinely different subject from Chapters 8-10's steady-state
      cost/latency/reliability concerns, with a brief, honest connecting
      note (a canary that rolls back on a Chapter-10-style reliability
      signal) rather than rebuilding Chapter 7's regression-testing or
      Chapter 10's reliability arguments under a new name. Hook: Hartwell
      Sports Media's "RecapCast" — a shortened live-broadcast recap
      template shipped to all twelve regional feeds at once, with no
      shadow or canary stage, whose new truncation logic broke on
      team-abbreviation periods and garbled the on-screen overlay for
      real viewers for twelve minutes before anyone noticed, then took
      six more minutes to fully roll back because the per-region routing
      map had been quietly consolidated into the same config file as the
      recap template six months earlier, so reverting the template alone
      didn't restore the routing state that had also changed — and the
      already-aired garbled overlay itself was, by then, simply something
      that had happened, not something any revert could undo. Teaches
      shadow deployment (observing a candidate against real traffic with
      output discarded), canary rollout with a real, stated
      promotion/rollback decision rule (a minimum sample size, a real
      error-rate ceiling and latency-regression ceiling relative to a
      known baseline, and "hold" as a first-class outcome, not just
      promote-or-rollback), rollback design (a real pre-declared trigger,
      rollback speed, what state actually restores, and the honest point
      that already-delivered user-facing output can never be undone), and
      config-vs-code separation (why a prompt/threshold/routing-weight
      change should be deployable independently of code, and what that
      buys operationally). All four core code examples
      (`shadow_compare()`, `canary_decision()`,
      `rollback_should_trigger()`, `is_config_deployable()`) were written
      as real, dependency-free Python and exercised against multiple real
      test scenarios each before being written into the lesson — full
      results disclosed in-lesson and in the audit. **Ran a live Ollama
      test honestly scoped to this chapter's own subject**, per the
      handoff brief's own framing that routing/decision logic fits this
      chapter's live test less directly than Chapters 9-10's raw-timing
      and induced-failure tests did: rather than forcing an artificial
      fit, this session simulated the canary's own promote/rollback
      decision against real measured latency numbers from actual live
      calls (two differently-configured request slices against the one
      locally available model, disclosed honestly as a limitation, not a
      true two-version A/B) — a real ~2.1x latency increase (canary mean
      7068ms vs. primary mean 3524ms across 5 real calls each), correctly
      producing a `"hold"` decision from `canary_decision()` because n=5
      is genuinely too small a sample to trust, demonstrating the
      function's own sample-size gate against real numbers rather than
      asserting it in the abstract. Eleven new fictional orgs (Hartwell
      Sports Media/RecapCast; Cobblestone Grocers/AisleAssist; eight
      practice-bank orgs — Widmore Freight Exchange, Applecross Dental
      Group, Fintry Credit Union, Duskgrove Regional Airport Authority,
      Rutherglen Water Authority, Kellbrook Public Library, Winterholt
      Senior Living, Norwynn Auto Auction; Vellcross Pharmacy
      Network/RefillNote for the project), all checked against the full
      exclusion list with zero collisions, verified programmatically.
      Grounded in 6 sources verified live this session, deliberately
      vendor-neutral across four independent origins (Martin Fowler's
      original canary-release description; the CNCF's Istio project for
      shadow/traffic-mirroring mechanics; both AWS CodeDeploy's and
      Google Cloud Deploy's own current canary implementations; AWS
      CodeDeploy's rollback-mechanics docs; LaunchDarkly's feature-flag
      framing for config-vs-code separation). Two other candidate fetches
      (an AWS whitepaper page and Google Cloud's general
      architecture-strategies landing page, both returning only
      navigation/title content with no extractable body text) were
      replaced with more specific, directly relevant pages that returned
      full readable content, disclosed in
      `quality-audits/chapter-11-audit.md` rather than masked. **All four
      registration-staleness locations were checked independently this
      session and found already current** — a genuinely different result
      from Chapter 10's own session, which found two real gaps; this
      does not mean the check can be skipped in a future session, since
      gaps have appeared in different locations across different
      sessions with no consistent pattern. Module 5's own combined
      assessment was correctly NOT scoped or built this session, per the
      explicit instruction that it's a Chapter 12 (or later) decision.
      `scripts/local_check.sh` passes all 6 checks clean through Chapter
      11. See `quality-audits/chapter-11-audit.md`.

## Pending / Not Started

- [ ] **Chapter 12 and beyond** — intentionally NOT built this session.
      This course builds one chapter at a time, validated before
      scaling — Module 5 (Chapters 11-12) is now one-half complete;
      Chapter 12 ("Observability for LLM Systems") completes Module 5 and
      is the natural next chapter — not a module boundary, continuing
      directly from Chapter 11's own deployment-pattern discipline. See
      "Next Recommended Task" below.
- [ ] **Module 3's combined "build-and-run" assessment** — evaluated
      during Chapter 7's session and explicitly deferred, not built. See
      `quality-audits/chapter-07-audit.md`'s "Module 3 assessment
      decision" section for the full reasoning and a concrete
      recommendation for the artifact shape the next session that picks
      this up should build. Still not picked up as of Chapter 10's
      session; not blocking.
- [x] **Module 4's combined "applied cost/latency/reliability
      engineering exercise" assessment** — built this session (not
      deferred), deliberately scoped smaller than a full chapter. See
      `quality-audits/chapter-10-audit.md`'s "Module 4 combined-
      assessment decision" section and
      `assessments/module-assessments/module-4-cost-latency-reliability-
      engineering-exercise/`.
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
  sessions that each found and fixed a real gap. Chapter 9's citation
  pass found 7 of 7 sources clean, after one search-suggested URL
  (`hackernoon.com/the-compounding-latency-crisis-of-multi-step-
  ai-workflows`) returned an HTTP 403 bot-gate and was replaced with a
  working alternative (Zylos Research), disclosed in
  `quality-audits/chapter-09-audit.md`. No staleness gap was found in
  Chapter 8's registration or `index.html`'s hero-stats/intro before
  Chapter 9's own entry was added. Chapter 10's citation pass found 6 of
  6 sources clean, after one attempted source (AWS's "Timeouts, Retries,
  and Backoff with Jitter," a JS-rendered page returning only page-shell
  metadata on fetch, no extractable body text) was replaced with Google's
  own SRE book chapter on cascading failures, disclosed in
  `quality-audits/chapter-10-audit.md`. **Two real staleness gaps were
  found and fixed this session, both previously undetected across every
  prior session's registration check**: `docs/curriculum/index.html`'s
  own `<p class="lede">` summary paragraph (stale since before Chapter 9
  shipped) and `README.md`'s "Current status" section (stale since
  before Chapter 2 shipped, still describing only Chapter 1 as live) —
  both fixed alongside Chapter 10's own registration, disclosed in
  `quality-audits/chapter-10-audit.md`. This confirms the standing
  discipline's own point: two consecutive clean `chapters-data.js`
  checks (Chapters 8 and 9) did not mean every registration surface was
  clean — `README.md`'s status section, specifically, had never been
  checked by any prior session. Chapter 11's citation pass found 6 of 6
  sources clean on final fetch, after two candidate fetches (an AWS
  whitepaper page and Google Cloud's general architecture-strategies
  landing page, both returning only navigation/title content with no
  extractable body text) were replaced with more specific pages that
  returned full, directly relevant content, disclosed in
  `quality-audits/chapter-11-audit.md`. No staleness gap was found in any
  of the four registration-staleness locations this session (`assets/
  chapters-data.js`, `index.html`'s hero-stats/intro, `docs/curriculum/
  index.html`'s chapter cards and its separate lede paragraph, and
  `README.md`'s status section) — a genuinely different result from
  Chapter 10's own session, which found two real gaps in two of these
  same four locations. All local checks pass as of this commit.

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
  Chapter 8's own forward-pointer rather than building it. **Module 4
  (Chapters 8-10) is now fully built**, and **Module 5 (Chapters 11-12)
  is now one-half built** — Chapter 11 (deployment patterns: shadow,
  canary, rollback, config-vs-code) opens Module 5 as a genuine module
  boundary from Module 4, the same relationship Chapter 8's own session
  identified for the Chapter 7-to-8 transition, naming how a *change*
  reaches production as a subject genuinely distinct from Module 4's
  steady-state cost/latency/reliability concerns, with one honest,
  explicit connecting note (a canary rolling back on a Chapter-10-style
  reliability signal) rather than re-deriving either Chapter 7's or
  Chapter 10's argument under a new name. Chapter 12 remains, and will
  complete Module 5. Chapter 13 (Module 6, the capstone) remains overall.

## Design Standards

See `docs/course-architecture.md` for the full standard. Chapter
completion bar matches the rest of the ecosystem (8 exercises/8
practice scenarios/8 interview questions, tested code before writing).

## Next Recommended Task

**Build Chapter 12, "Observability for LLM Systems"** — completes Module
5 (Shipping and Operating LLM Systems), per
`docs/curriculum/CURRICULUM_MAP.md`. This is **not a module boundary** —
it continues Module 5 directly from Chapter 11's deployment-pattern
discipline. Module 5's stated purpose is "get a feature into production
and keep it observable once it's there"; Chapter 11 covered the first
half (getting a change in safely), and Chapter 12 covers the second
half: "instrument a pipeline for real observability." Chapter 12's own
planned scope per the roadmap/chapters-data.js description: "Logging,
tracing, and monitoring that predicts an incident, not just records
one." With Chapter 12 built, Module 5 (Chapters 11-12) will be fully
complete, and **its own combined assessment
("deployment-plan + observability-instrumentation review," per
`CURRICULUM_MAP.md`) becomes evaluable for the first time** — that
decision belongs to Chapter 12's own session, the same way Chapter 10's
session made Module 4's decision once Chapters 8-10 all existed, and
Chapter 7's session made (and deferred) Module 3's decision. Don't
silently skip making that call; make it explicitly, with real reasoning,
one way or another.

Real build notes from this session, so Chapter 12 doesn't re-derive or
re-litigate what Chapters 1-11 already settled:

- **Chapter 12 continues Module 5, it does not open a new module** —
  Chapter 11 already opened Module 5's own frame (getting a change into
  production safely); Chapter 12's job is the second half of that same
  module's stated purpose (staying able to see what's happening once
  it's there). It's reasonable, and likely correct, for Chapter 12 to
  open by naming observability as what a team needs *after* a change has
  shipped safely (Chapter 11's job) — logging, tracing, and monitoring
  that let a team see and diagnose what a live system is actually doing,
  not just whether the last deploy went well.
- **Watch for the analogous trap this chapter's own subject invites**:
  observability (logging, tracing, monitoring) is directly adjacent to,
  but distinct from, several things this course has already built:
  Chapter 5's evaluation harness (measuring output *quality* against a
  golden set, offline, not what a live production system is doing right
  now), Chapter 8's cost tracking and Chapter 9's latency measurement
  (Module 4 already taught measuring cost-per-request and TTFT/TTLT —
  Chapter 12's job is building the logging/tracing infrastructure that
  makes those numbers observable continuously in production, not
  re-deriving why cost or latency matter), and Chapter 11's own canary
  decision rule (which already consumes real error-rate and latency
  *signals* — Chapter 12 is likely where those signals actually get
  produced and instrumented, a legitimate forward-connection to name,
  not a redundant rebuild). A brief, honest note connecting Chapter 12's
  monitoring to Chapter 11's canary/rollback triggers (the observability
  a canary's decision rule depends on has to come from somewhere — this
  chapter is where it comes from) is a strong, legitimate frame; rebuilding
  Chapter 5's evaluation-harness argument or Chapters 8-9's cost/latency-
  measurement arguments under a new name is not. Chapter 12's own depth
  should stay on observability mechanics specifically: structured
  logging for LLM calls (what a real log entry needs to capture — prompt
  version, model version, latency, cost, and output — to be useful during
  an incident), distributed tracing across a multi-step pipeline (Chapter
  9's own sequential-pipeline example is a natural candidate to trace),
  and monitors/alerts designed to predict or catch an incident early
  rather than just record that one happened after the fact (per the
  roadmap description's own "predicts an incident, not just records
  one").
- **New fictional org(s) needed, distinct from every org used so far** —
  see `quality-audits/chapter-11-audit.md` for the full running list
  across this repo and `ai-security-for-everyone`; extend rather than
  restart it. Full list through Chapter 11 (100 orgs across this repo,
  plus `ai-security-for-everyone`'s own list) is reproduced in
  `quality-audits/chapter-11-audit.md`'s "Fictional-org exclusion check"
  section — read that section directly rather than this file, so the
  list doesn't have to be duplicated and kept in sync in two places.
  **Chapter 11 orgs, now also taken**: Hartwell Sports Media/RecapCast
  (lesson), Cobblestone Grocers/AisleAssist (exercises), Widmore Freight
  Exchange, Applecross Dental Group, Fintry Credit Union, Duskgrove
  Regional Airport Authority, Rutherglen Water Authority, Kellbrook
  Public Library, Winterholt Senior Living, Norwynn Auto Auction
  (practice), Vellcross Pharmacy Network/RefillNote (project).
- **Re-verify every citation live, every session** — do not reuse any
  prior chapter's citations without re-fetching, even to the same real
  source. Every chapter so far has caught at least one host-move,
  bot-gate, dead-URL, or unparseable-fetch issue — Chapter 11's own
  session hit two pages (an AWS whitepaper page and Google Cloud's
  general architecture-strategies landing page) that returned only
  navigation/title content with no extractable body text, replaced with
  more specific pages that returned full readable content — don't assume
  a twelfth session's fetches will all come back clean without testing.
  Observability has strong, well-documented vendor and standards
  material (OpenTelemetry as a vendor-neutral standard; Datadog, Grafana/
  Prometheus, and cloud-vendor logging/tracing/APM docs) — apply the same
  vendor-neutrality discipline Chapters 5-11 used, citing OpenTelemetry
  or a similar standard alongside vendor implementations where practical
  rather than presenting one vendor's dashboard as the general pattern.
- **Re-check Ollama fresh** — `curl http://localhost:11434/api/tags` and
  `/api/chat` both (bounded timeout, disclose honestly). Chapter 10's
  session found real, genuine variability within a single session (two
  fast deterministic failures; a valid-request case that timed out
  repeatedly before succeeding at 74.061s, then a 1.988s warm call);
  Chapter 11's session found a clean, real ~2.1x latency difference
  between two differently-configured request slices (5 calls each, no
  failures) — don't assume a twelfth session will see any particular
  pattern; test fresh and disclose honestly. Chapter 12's own subject
  (observability: logging, tracing, monitoring) is a natural fit for a
  live test — for example, wrapping a real Ollama call in a structured
  log entry and confirming what it actually captures (latency, token
  counts, model name), or tracing a real multi-step pipeline call the
  way Chapter 9's own sequential example did — worth attempting for real
  rather than describing a logging schema in the abstract only.
- **Before registering Chapter 12 in `assets/chapters-data.js`,
  `docs/curriculum/index.html`, and `index.html`, double check Chapter
  11's entry is still correctly marked "Live" with a working `path`/
  `href`, and independently check all four locations named in Chapter
  11's own handoff brief: `index.html`'s hero-stats block, `index.html`'s
  "All Chapters" intro paragraph, `docs/curriculum/index.html`'s own
  `<p class="lede">` summary paragraph (a genuinely separate location
  from the chapter cards above it), AND `README.md`'s "Current status"
  section.** This exact check has now found and fixed a real gap in four
  separate prior sessions (Chapter 5's missing `path`, found during
  Chapter 6's session; `index.html`'s stale hero stats, found during
  Chapter 7's session; `docs/curriculum/index.html`'s stale lede
  paragraph and `README.md`'s entirely-unchecked stale status section,
  both found during Chapter 10's session) and found **no** staleness in
  three sessions total (Chapters 8 and 9's own sessions each re-verified
  the prior chapter's `chapters-data.js` registration and found it
  already correct; Chapter 11's own session found all four locations
  already current) — don't treat any number of clean checks in a row as
  proof every registration surface is clean going forward; check all
  four locations independently, every session, regardless of how many
  consecutive prior sessions found them clean.
- **Module 4's combined assessment
  (`assessments/module-assessments/module-4-cost-latency-reliability-
  engineering-exercise/`) remains built from Chapter 10's session, not
  Chapter 12's concern** — noted here only so Chapter 12 doesn't
  accidentally re-open or duplicate it. **Module 5's own combined
  assessment is Chapter 12's session's decision to make** (see above),
  once Chapter 12 itself is built and both Chapters 11 and 12 exist.
- Do not build Chapter 13 in the same pass — one chapter at a time,
  validated before scaling, is this course's own standing discipline.
