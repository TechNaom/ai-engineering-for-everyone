# AI_HANDOFF.md — AI Engineering for Everyone

Read this before touching anything in this repo. It's written so any AI
coding assistant can pick this up cold, with zero prior context, and
not redesign decisions that were already made.

## What this repository is

A new, open-source, free-to-read (and free-to-*run*) technical course
teaching the production engineering discipline around building and
operating LLM-powered systems — the LLM engineering stack, system
design, prompt engineering as a versioned software artifact,
evaluation-driven development, cost/latency/reliability engineering,
deployment patterns, and observability — part of the **TechNaom "for
Everyone"** course ecosystem. Sits above and between
`genai-for-everyone` (literacy), `rag-for-everyone`/`mcp-for-everyone`
(architecture-specific depth), `ai-coding-agents-for-everyone` (one
application category), and `ai-security-for-everyone` (security,
assumes the system already works) — see `docs/discovery-notes.md` for
the full, grep-verified positioning argument.

## Design philosophy (non-negotiable)

Same as the rest of the ecosystem: story-first, layered depth for
multiple personas, no shallow tutorials, 13 chapters, don't pad, all
content original. **Engineering-specific addition**: every practice
taught must connect back to a real production failure mode it
prevents — never presented as abstract "best practice." Every hands-on
artifact (an eval harness, a cost calculation, a retry policy) must be
real, runnable code tested before being written into a lesson, per
`CONTRIBUTING.md`'s non-negotiable "test before you write" rule.

## Current state (as of 2026-08-15 — discovery, scaffold, and Chapter 1 complete, STOPPED HERE)

**Read `PROJECT_STATE.md` for the authoritative, up-to-date status.**

- Directory skeleton complete (with `.gitkeep` in every empty dir from
  the start — verified no dir was missed before the final commit, the
  bug that bit two prior sibling courses).
- `docs/discovery-notes.md`, `docs/curriculum/CURRICULUM_MAP.md`,
  `docs/curriculum/index.html`, `docs/course-architecture.md` all
  built and internally consistent with each other and with
  `assets/chapters-data.js`.
- `templates/` and shared `assets/` copied from `ai-security-for-everyone`
  and rebranded (`window.AIEFE_MODULES`, `window.AIEFEProgress`,
  `aiefe-progress` localStorage key) — structure only, no content
  reused.
- **CI (`.github/workflows/ci.yml`) and `scripts/local_check.sh`**
  copied from `ai-security-for-everyone` and adapted for this course's
  13-chapter slugs.
- **Homepage (`index.html`) and roadmap (`docs/curriculum/index.html`)
  built from day one**, not deferred.
- **Chapter 1 ("The LLM Engineering Stack") is built and complete** —
  the reference chapter. See `quality-audits/chapter-01-audit.md`.
  Its project is a real, graded L1 Guided project ("Diagnose
  BillBuddy's Stack Gaps"), not a preview placeholder.
- **Git repo initialized and committed this session** (see the commit
  hash reported alongside this handoff in the session's final report,
  or run `git log -1` in this repo). **Not pushed anywhere, no remote
  added** — confirmed with `git remote -v` returning empty.

## Naming conventions

- Chapter folders: `chapters/chapter-NN-kebab-slug/`, matching the rest
  of the ecosystem.
- Repo name: `ai-engineering-for-everyone`, currently local-only.

## What NOT to change

- Don't restructure the repo layout without checking
  `docs/course-architecture.md` — mirrors `ai-security-for-everyone`
  deliberately.
- **Don't build Chapters 2-13's content without a human reviewing
  `docs/discovery-notes.md`'s positioning and cross-course overlap
  check first.** This is the explicit, deliberate stop point for this
  build — not a resource limit, a workflow-discipline choice stated in
  the original task.
- Use the rich per-chapter file pattern (`lesson.html`, `quiz.html`,
  `interview-questions.html` + `.md`,
  `exercises/practice/project/{index.html,starter.py,solution.py,
  README.md}`, plus `RUBRIC.md` for a real project) from Chapter 1
  onward — this course has no "later chapters" exception, matching
  `ai-security-for-everyone`'s own precedent.
- Don't copy lesson content, examples, or project stories from any
  sibling TechNaom repo — structure/templates only.
- Don't claim a live Ollama chat transcript that wasn't actually
  observed. This session's `/api/chat` timeout (18s, exit code 28,
  `/api/tags` worked fine) is disclosed directly inside `lesson.html`
  itself, not just in the quality audit — keep that disclosure pattern
  for any future chapter depending on a live model call, and re-check
  Ollama's status fresh each time rather than assuming this session's
  result still holds.
- Don't push to GitHub, add a remote, or create a GitHub repo without
  explicit human instruction — this session deliberately did not.

## Current task

**Nothing further this session.** Discovery, curriculum map, repo
scaffold, and Chapter 1 (reference chapter) are complete.
**STOPPED HERE per workflow discipline: the full 13-chapter curriculum
proposal needs human review of the positioning/scope before mass-
building Chapters 2-13.**

## Next task after that

1. Human review of `docs/discovery-notes.md` and
   `docs/curriculum/CURRICULUM_MAP.md` — confirm or redirect the
   13-chapter/6-module scope.
2. Build Chapter 2 ("System Design for LLM-Powered Features") to
   Chapter 1's depth standard, re-checking Ollama's live status fresh
   at that time (it may differ from this session's result).
3. Continue module by module per `docs/curriculum/CURRICULUM_MAP.md`.

## Important architectural decisions (see PROJECT_STATE.md for full detail)

1. Model/API policy inherited from `ai-coding-agents-for-everyone` and
   `ai-security-for-everyone`: `openai` package pointed at Ollama's
   local endpoint by default, zero cost/key, documented hosted-provider
   swap.
2. 13 chapters, 6 modules — deliberate ecosystem-consistency choice.
3. Static site, no backend, mirrors `ai-security-for-everyone` exactly.
4. Architecture-agnostic scope: doesn't duplicate any sibling course's
   architecture-specific depth (RAG, MCP, coding agents, security) —
   builds on top, links back, grep-verified in `docs/discovery-notes.md`.
5. Chapter 1 ships a real, graded L1 Guided project from day one, not a
   deferred preview.
