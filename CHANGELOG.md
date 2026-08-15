# Changelog

All notable changes to this course are documented here. Format is
loosely based on [Keep a Changelog](https://keepachangelog.com/).

## [Unreleased]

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
