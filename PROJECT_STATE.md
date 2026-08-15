# PROJECT_STATE.md — AI Engineering for Everyone

LAST_UPDATED: 2026-08-15

## What this repository is

A new, open-source, free-to-read (and free-to-*run*) technical course
teaching the production engineering discipline around building and
operating LLM-powered systems — the LLM engineering stack, prompt
engineering as a software artifact, evaluation-driven development,
cost/latency/reliability engineering, deployment, and observability —
part of the **TechNaom "for Everyone"** course ecosystem. Structural
reference: `ai-security-for-everyone` (the most recently completed,
most refined pattern in the ecosystem as of this build).

## Current state (as of 2026-08-15)

**Discovery, curriculum map, full repo scaffold, and Chapter 1 (the
reference chapter) are complete. The build STOPPED HERE deliberately,
per workflow discipline.**

- `docs/discovery-notes.md`: full course vision, grep-verified
  cross-course overlap check against every sibling TechNaom course's
  curriculum map, personas, prerequisites, outcomes, the proposed
  13-chapter/6-module curriculum, capstone definition, differentiators,
  and cross-course links (backward and forward).
- `docs/curriculum/CURRICULUM_MAP.md` and `docs/curriculum/index.html`:
  the full 13-chapter, 6-module roadmap in the ecosystem's established
  format.
- `docs/course-architecture.md`: architecture decisions, including this
  session's live Ollama reachability check.
- Full directory skeleton: `chapters/chapter-01-*` through
  `chapters/chapter-13-*`, with `.gitkeep` in every empty directory
  from the start (chapters 2-13's `exercises/`, `practice/`,
  `project/` subdirectories; `assessments/*`; `quality-audits/`;
  `codebase/*`).
- `templates/`, `assessments/`, shared `assets/` (style.css, sidebar.js,
  progress.js, quiz-engine.js, home.js, `chapters-data.js` wired to the
  real 13-chapter roster) — copied from `ai-security-for-everyone` and
  rebranded to `AIEFE_MODULES` / `AIEFEProgress` / `aiefe-progress`.
- Root `index.html` and `docs/curriculum/index.html` built from day
  one, both reflecting "1 of 13 chapters live."
- `.github/workflows/ci.yml` and `scripts/local_check.sh` copied from
  `ai-security-for-everyone` and adapted for this course's chapter
  slugs and `AIEFE_MODULES` global.
- `README.md`, `CONTRIBUTING.md`, `CHANGELOG.md`, `LICENSE` (MIT) +
  `LICENSE-CONTENT` (CC BY 4.0), this file, and `AI_HANDOFF.md`.
- **Chapter 1 ("The LLM Engineering Stack") is built and complete**:
  `lesson.html`, `quiz.html`, `interview-questions.md` + `.html` (8
  questions across all 4 levels), `exercises/` (8 tasks, 5
  production-gear, with a real Python autograder scoring 24/24 on the
  reference solution), `practice/` (8 independent scenarios, autograder
  scoring 8/8), and a real, graded `project/` (the L1 Guided project —
  "Diagnose BillBuddy's Stack Gaps" — with `README.md`, `RUBRIC.md`,
  `starter.py`, `solution.py` passing its own structural self-check,
  and `index.html`). See `quality-audits/chapter-01-audit.md` for the
  full, honest self-assessment.

## Naming conventions

- Chapter folders: `chapters/chapter-NN-kebab-slug/`, matching the rest
  of the ecosystem.
- Repo name: `ai-engineering-for-everyone` (local path only this
  session — **not pushed to GitHub, no remote added**; see "What NOT to
  do" below).

## What NOT to change

- Don't restructure the repo layout without checking
  `docs/course-architecture.md` — mirrors `ai-security-for-everyone`
  deliberately.
- Don't build Chapters 2-13's content without a human reviewing
  `docs/discovery-notes.md`'s positioning and the 13-chapter/6-module
  proposal first — this is the explicit stop point for this session,
  stated in the task and re-stated here for any future session picking
  this up.
- Don't copy lesson content, examples, or project stories from any
  sibling TechNaom repo — structure/templates only, verified this
  session.
- Don't claim a live Ollama chat transcript that wasn't actually
  captured — this session's `/api/chat` timeout is disclosed directly
  in `lesson.html` itself and must stay disclosed in any future
  chapter that depends on a live model call.

## Ollama status (checked fresh this session, before any chapter was written)

- `GET http://localhost:11434/api/tags` — succeeded, returned one
  installed model (`llama3.2:latest`, 3.2B, Q4_K_M).
- `POST http://localhost:11434/api/chat` — timed out (curl exit code
  28, 18-second timeout), on every attempt. Same behavior every sibling
  TechNaom course has independently reported in this sandbox.
- **Consequence**: Chapter 1 contains no claimed live model transcript.
  Its cost figures and incident mechanism are grounded in real, live-
  fetched sources (see `lesson.html`'s Sources section), and the
  limitation is disclosed directly in the lesson text, not only here.

## Validation performed this session

- `scripts/local_check.sh` run and passing (see
  `quality-audits/chapter-01-audit.md` for the full output and any
  caveats).
- All of Chapter 1's `solution.py` files (exercises, practice, project)
  run cleanly and score a perfect/passing result.
- A standalone Python link-walker script checked internal hrefs/srcs
  across the scaffolded site (see the quality audit for exact
  files-scanned / links-checked / broken-count numbers).

## Current task

**Nothing further this session.** Discovery, curriculum map, repo
scaffold, and Chapter 1 (reference chapter) are complete.
**STOPPED HERE per workflow discipline: the full 13-chapter curriculum
proposal needs human review of the positioning/scope in
`docs/discovery-notes.md` before Chapters 2-13 get mass-built.**

## Next Recommended Task

1. A human reviews `docs/discovery-notes.md`'s positioning, the
   cross-course overlap check, and the proposed 13-chapter/6-module
   curriculum in `docs/curriculum/CURRICULUM_MAP.md` — confirm, or
   redirect scope, before any further chapters are built.
2. Once confirmed: build Chapter 2 ("System Design for LLM-Powered
   Features") to the same depth as Chapter 1, following the same
   sequence (lesson, quiz, interview questions, exercises, practice,
   project) and re-checking Ollama's live status fresh at that time —
   its behavior may have changed since this session.
3. Routine items once ready to publish: `git init` was completed this
   session (see `AI_HANDOFF.md` for the commit hash); creating an
   actual GitHub repo, adding a remote, and pushing were explicitly
   **not** done this session and are a human decision, not an
   automatic next step.

## Important architectural decisions

1. Model/API policy inherited directly from `ai-coding-agents-for-everyone`
   and `ai-security-for-everyone`: `openai` package pointed at Ollama's
   local endpoint by default, zero cost/key, documented hosted-provider
   swap — more directly relevant here than in most sibling courses,
   since this course's cost/latency chapters need production-realistic
   numbers a local model can't represent.
2. 13 chapters, 6 modules — a deliberate consistency choice matching
   `ai-security-for-everyone`'s sizing model, not a topic-driven
   accident.
3. Static site, no backend, mirrors `ai-security-for-everyone` exactly.
4. Architecture-agnostic by design: this course's disciplines
   (evaluation, cost/latency, deployment, observability) apply
   regardless of whether the underlying feature is a plain prompt, RAG,
   fine-tuning, or an agent — explicitly does not re-teach any single
   architecture pattern owned by a sibling course (see
   `docs/discovery-notes.md`'s Section 2/10 for the full,
   grep-verified overlap check).
5. Chapter 1's project is a real, graded L1 Guided project (not a
   preview placeholder) — a deliberate choice to ship real hands-on
   depth in the reference chapter from day one.
