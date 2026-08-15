# PROJECT_STATE.md — AI Engineering for Everyone

Last updated: 2026-08-15 (Discovery, curriculum map, repo scaffold, and
Chapter 1 — the reference chapter — complete. **Stopped here per
workflow discipline.**)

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
- [x] **Step 5: Validation** — `scripts/local_check.sh` passes all 6
      checks clean (folders, placeholder scan, Python syntax, every
      `solution.py` runs to completion with a perfect score, JS syntax +
      chapter-path validation, secret scan). A standalone link-walker
      checked all 8 real content HTML files this chapter shipped: **89
      internal href/src targets, 0 broken**.

## Pending / Not Started

- [ ] **Chapters 2-13** — intentionally NOT built this session. Per the
      TechNaom master workflow (Discovery → Curriculum Map → Repo
      Architecture → Reference Chapter → Validation → **stop**), this is
      the deliberate stopping point: the full 13-chapter curriculum
      proposal (see `docs/discovery-notes.md` and
      `docs/curriculum/CURRICULUM_MAP.md`) needs human review of its
      positioning and scope before mass-building the rest. Every prior
      course in this ecosystem was built this way.
- [ ] Push to GitHub, create the repo, enable Pages — **not done**,
      deliberately, per the task's explicit instruction not to push or
      add a remote this session. Local commit only.
- [ ] Module 1's second half (Chapter 2, "System Design for LLM-Powered
      Features") — the natural next chapter once the course's
      positioning is confirmed.

## Known Issues

- None blocking. One citation (opsmeter.io) was found stale (expired
  TLS certificate) during this session's own validation pass and was
  replaced with a freshly live-verified source before this file was
  written — see `quality-audits/chapter-01-audit.md` for the full
  account. All local checks pass as of this commit.

## Open Decisions

- **License**: MIT (code) + CC BY 4.0 (content), matching the rest of
  the ecosystem.
- **GitHub org/publish target**: `github.com/TechNaom/ai-engineering-for-everyone`,
  intended to match every sibling course's convention — **not created
  on GitHub yet**, and this session does not create it, per the task's
  explicit instruction; pending human review and confirmation.
- **13-chapter positioning and module/chapter breakdown**: proposed and
  documented in `docs/discovery-notes.md` and
  `docs/curriculum/CURRICULUM_MAP.md`, but genuinely a judgment call
  made without live human confirmation this session — flagged
  explicitly for review before Chapters 2-13 get built.

## Design Standards

See `docs/course-architecture.md` for the full standard. Chapter
completion bar matches the rest of the ecosystem (8 exercises/8
practice scenarios/8 interview questions, tested code before writing).

## Next Recommended Task

**Human review of `docs/discovery-notes.md` and
`docs/curriculum/CURRICULUM_MAP.md`'s positioning and 13-chapter
proposal.** Once confirmed (or redirected), the next chapter to build is
Chapter 2, "System Design for LLM-Powered Features" — starts Module 1's
second half, and is the chapter where the prompt-vs-RAG-vs-fine-tune-
vs-agent decision framework (named as a key differentiator in Discovery)
gets built out in full. Do not mass-build Chapters 2-13 in one pass —
this course's own standing discipline, inherited from every sibling
course, is one chapter at a time, validated before scaling.
