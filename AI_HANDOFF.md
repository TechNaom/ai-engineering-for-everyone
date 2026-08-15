# AI_HANDOFF.md — AI Engineering for Everyone

Read this before touching anything in this repo. It's written so any AI
coding assistant can pick this up cold, with zero prior context, and
not redesign decisions that were already made.

## What this repository is

An open-source, free-to-read (and free-to-*run*) technical course
teaching the production engineering discipline around building and
operating LLM-powered systems — the LLM engineering stack, system
design, prompt engineering as software, evaluation-driven development,
cost/latency/reliability engineering, deployment, and observability —
part of the **TechNaom "for Everyone"** course ecosystem. Follows the
same detailed master course-building prompt as every sibling course.

## Design philosophy (non-negotiable)

Same as the rest of the ecosystem: layered depth for 4 personas,
story-first, no shallow tutorials, 13 chapters, don't pad; all content
original.

**Engineering-specific addition (non-negotiable)**: every practice
taught must be tied to a real, concrete production failure mode it
prevents — never presented as abstract "best practice." Every hands-on
artifact must be real, runnable code, tested before it's written into a
lesson.

## Current state (as of 2026-08-15)

**Read `PROJECT_STATE.md` for the authoritative, up-to-date status.**
Short version: **Discovery, curriculum map, full repo scaffold, and
Chapter 1 (the reference chapter) are complete. Chapters 2-13 are
intentionally NOT built** — this repo deliberately stopped after the
reference chapter, per the TechNaom master workflow (Discovery →
Curriculum Map → Repo Architecture → Reference Chapter → Validation →
**stop for human review**). Do not mass-build Chapters 2-13 without
that review happening first.

- Directory skeleton (`.gitkeep` in every not-yet-built chapter
  directory from the start — the bootstrap bug found in two prior
  sibling courses, where an empty dir's `.gitkeep` gets missed and CI's
  structure-check catches it on the first real run, is avoided here by
  starting with it in place), `docs/curriculum/CURRICULUM_MAP.md`,
  `docs/discovery-notes.md`, `docs/course-architecture.md`, `README.md`,
  this file, `PROJECT_STATE.md`, `LICENSE`/`LICENSE-CONTENT`,
  `CONTRIBUTING.md`, `CHANGELOG.md`.
- `templates/` and shared `assets/` copied from `ai-security-for-everyone`
  and rebranded (`window.AIEFE_MODULES`, `window.AIEFEProgress`,
  `aiefe-progress` localStorage key) — structure only, no content reused.
- **CI (`.github/workflows/ci.yml`) and `scripts/local_check.sh`**
  copied from `ai-security-for-everyone` and adapted.
- **Homepage (`index.html`) and roadmap
  (`docs/curriculum/index.html`) built from day one**, showing Chapter 1
  live and Chapters 2-13 as planned.
- **NOT pushed to GitHub. No remote added.** Local `git commit` only,
  per the task's explicit instruction — this is a brand-new course
  whose positioning hasn't been reviewed by a human yet.
- **Chapter 1 ("The LLM Engineering Stack") is built and live** — the
  reference chapter. See `quality-audits/chapter-01-audit.md`.

## Naming conventions

- Chapter folders: `chapters/chapter-NN-kebab-slug/`, matching the rest
  of the ecosystem.
- Repo name: `ai-engineering-for-everyone`, intended GitHub org
  `TechNaom`, public, `main` branch — **not yet created on GitHub**.

## What NOT to change

- Don't restructure the repo layout without checking
  `docs/course-architecture.md` — mirrors `ai-security-for-everyone`
  deliberately.
- Don't assume a specific model's behavior without testing it against
  the real, installed model first — same test-before-write discipline
  as every sibling course. Ollama's `/api/chat` endpoint hung past an
  18-second timeout every attempt this session (consistent with every
  sibling course's independently reported experience in this sandbox);
  `/api/tags` worked fine. Re-check and disclose honestly, don't assume
  it's fixed or still broken without testing.
- Every code example — every eval harness, cost tracker, retry wrapper,
  logging shim — must be run for real before being written into a
  lesson. A claimed number that wasn't actually measured is the exact
  "it looked good in the demo" failure mode this course exists to
  teach people out of.
- **Re-verify every external citation live before trusting a prior
  session's fetch, not just on first use.** This session's own
  validation pass caught a real, live example: a citation to
  opsmeter.io (drafted earlier in the same session) had gone stale by
  the time of the validation re-check — the domain's TLS certificate
  had expired. It was replaced with a freshly verified source
  documenting the same mechanism, disclosed in both `lesson.html`'s own
  Sources section and `quality-audits/chapter-01-audit.md`. Don't
  assume a citation is still good just because it was good when first
  fetched earlier in the same session.
- Don't copy lesson content, examples, or project stories from any
  sibling TechNaom repo — structure/templates only.
- **Do not mass-build Chapters 2-13 without human review of
  `docs/discovery-notes.md`'s positioning first** — this is the
  explicit stopping point this session's task required, not an
  oversight.

## Current task

**Discovery, curriculum map, repo scaffold, and Chapter 1 are complete.
STOPPED HERE per workflow discipline.** The full 13-chapter curriculum
proposal (`docs/discovery-notes.md`, `docs/curriculum/CURRICULUM_MAP.md`)
needs human review of its positioning/scope before Chapters 2-13 get
built, the same discipline every prior course in this ecosystem followed
at this exact stage.

## Next task after that

Once positioning is confirmed (or redirected): build **Chapter 2,
"System Design for LLM-Powered Features"** — starts Module 1's second
half, and is where the prompt-vs-RAG-vs-fine-tune-vs-agent decision
framework (a named differentiator in Discovery) gets built out in full,
one chapter at a time, validated before scaling — the same discipline
every sibling course followed.

## Important architectural decisions (see PROJECT_STATE.md for full detail)

1. Model/API policy inherited directly from `ai-coding-agents-for-everyone`
   and `ai-security-for-everyone`: `openai` package pointed at Ollama's
   local endpoint by default, zero cost/key, documented hosted-provider-
   swap option — more relevant here than in prior courses since
   cost/latency chapters (8-9) need production-representative numbers a
   local model can't give.
2. 13 chapters, focused-topic sizing.
3. Static site, no backend, mirrors `ai-security-for-everyone` exactly.
4. Deliberately architecture-agnostic — does NOT duplicate
   `rag-for-everyone`'s or `mcp-for-everyone`'s/`ai-coding-agents-for-everyone`'s
   architecture-specific depth; teaches the discipline that applies
   regardless of which architecture a feature uses, and explicitly
   teaches how to *choose* between them.
5. Positioned as the shared engineering foundation future courses
   (Context Engineering, LLM Evaluation, expanded Agentic AI,
   Observability, Governance, Multimodal, Deployment, AI Architecture)
   build on — see `docs/discovery-notes.md` section 9 for the full
   forward cross-link list.
