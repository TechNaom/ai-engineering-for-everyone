# Changelog

All notable changes to this course are documented here. Format is
loosely based on [Keep a Changelog](https://keepachangelog.com/).

## [Unreleased]

### Added — 2026-08-15 — Chapter 2, completing Module 1

- **Chapter 2 — "System Design for LLM-Powered Features"**
  (`chapters/chapter-02-system-design-for-llm-powered-features/`):
  `lesson.html`, `quiz.html`, `interview-questions.md` + `.html`, 8
  exercises (5 production-gear) with `README.md`, 8 practice scenarios
  with `README.md`, a full project (`RUBRIC.md`, `starter.py`,
  `solution.py`) — **completing Module 1's L1 Guided project**
  (Chapter 1 diagnosed an existing system's stack gaps; Chapter 2's
  project designs a new system's architecture from a business
  requirement, per the curriculum map's project ladder).
- New fictional scenario, distinct from Chapter 1's and every practice-
  bank org used so far in this repo, and cross-checked against
  `ai-security-for-everyone`'s exclusion lists: Thornwell Brokerage's
  "PortfolioPilot," a customer-facing, streaming portfolio Q&A
  assistant — a genuinely different system shape from Chapter 1's
  internal, asynchronous ticket-triage assistant. Exercises use
  Driftwood Grocers/SubSwap (a multi-step order-substitution workflow);
  the project uses Amberlea Dental Group/SmileLine (a healthcare-
  adjacent scheduling and triage assistant).
- Teaches the request-path decision (sync/async/streaming), the
  deterministic/nondeterministic split, the prompt-vs-RAG-vs-fine-tune-
  vs-agent architecture decision (a named course differentiator),
  failure-mode enumeration, mapping Chapter 1's six-layer stack onto a
  concrete design, and a repeatable six-step design-review method.
- Grounded in 6 real, live-verified sources this session (OpenAI's
  streaming and function-calling guides, Anthropic's "Building
  Effective Agents," Glean's RAG-vs-fine-tuning comparison, Deep
  Engineering's core LLM system-design patterns write-up, and
  FutureAGI's 2026 LLM deployment checklist).
- **Ollama re-checked fresh this session**: `/api/tags` OK, `/api/chat`
  timed out again (consistent with Chapter 1's finding and every
  sibling course's reported sandbox behavior) — disclosed directly in
  the lesson text.
- **Quality audit** (`quality-audits/chapter-02-audit.md`).
- Registered in `assets/chapters-data.js` (path added to the existing
  placeholder entry), and marked live in `index.html` and
  `docs/curriculum/index.html`.
- Site-wide link check (14 real content HTML files, excluding
  `templates/`): 160 internal href/src targets, 0 broken.

### Added — 2026-08-15 — Initial build: discovery, scaffold, Chapter 1

- **Discovery and positioning** (`docs/discovery-notes.md`): course
  vision, personas, prerequisites, outcomes, the proposed 13-chapter/
  6-module curriculum, capstone definition, differentiators, and a
  grep-verified cross-course overlap check against every sibling
  TechNaom course's curriculum map.
- **Curriculum map** (`docs/curriculum/CURRICULUM_MAP.md`) and styled
  roadmap (`docs/curriculum/index.html`), matching
  `ai-security-for-everyone`'s established format exactly.
- **Course architecture** (`docs/course-architecture.md`), including
  this session's live Ollama reachability check (`/api/tags` OK,
  `/api/chat` timed out — consistent with every sibling course's
  reported behavior in this sandbox).
- **Full repo scaffold**: `chapters/chapter-01-*` through
  `chapters/chapter-13-*` (Chapter 1 fully built, Chapters 2-13
  scaffolded with `.gitkeep` in every empty directory from the start),
  `templates/`, `assessments/`, `quality-audits/`, shared `assets/`
  (style.css, sidebar.js, progress.js, quiz-engine.js, home.js,
  chapters-data.js — copied from `ai-security-for-everyone` and
  rebranded to `AIEFE_MODULES` / `AIEFEProgress` / `aiefe-progress`),
  root `index.html`, `README.md`, `PROJECT_STATE.md`, `AI_HANDOFF.md`,
  `CONTRIBUTING.md`, `LICENSE` + `LICENSE-CONTENT` (MIT code + CC BY
  4.0 content), `.github/workflows/ci.yml`, `scripts/local_check.sh`.
- **Chapter 1 — "The LLM Engineering Stack"** (the reference chapter):
  `lesson.html`, `quiz.html`, `interview-questions.md` + `.html`, 8
  exercises (5 production-gear) with `README.md`, 8 practice scenarios
  with `README.md`, a full project with `RUBRIC.md`. Grounded in real,
  live-fetched sources (cited in the lesson), with an honest disclosure
  of this session's Ollama live-testing limitation stated directly in
  the lesson text.
- **Quality audit** (`quality-audits/chapter-01-audit.md`) with honest
  self-critique, named gaps, and disclosed limitations.
- Initial git commit — deliberately **stopped here** per workflow
  discipline: the full 13-chapter curriculum needs human review of its
  positioning/scope before Chapters 2-13 get mass-built. See
  `PROJECT_STATE.md` and `AI_HANDOFF.md` for the full status and next
  steps.
