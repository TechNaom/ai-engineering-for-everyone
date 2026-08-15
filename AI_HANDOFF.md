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
Chapters 1-2 are complete — Module 1 (the Engineering Mental Model) is
fully shipped.** This repo builds one chapter at a time, validated
before scaling, per the TechNaom master workflow. Chapters 3-13 are
intentionally NOT built yet.

- Directory skeleton (`.gitkeep` in every not-yet-built chapter
  directory from the start — the bootstrap bug found in two prior
  sibling courses, where an empty dir's `.gitkeep` gets missed and CI's
  structure-check catches it on the first real run, is avoided here by
  starting with it in place; `.gitkeep` was removed from
  `chapters/chapter-02-*/` once that chapter had real content),
  `docs/curriculum/CURRICULUM_MAP.md`, `docs/discovery-notes.md`,
  `docs/course-architecture.md`, `README.md`, this file,
  `PROJECT_STATE.md`, `LICENSE`/`LICENSE-CONTENT`, `CONTRIBUTING.md`,
  `CHANGELOG.md`.
- `templates/` and shared `assets/` copied from `ai-security-for-everyone`
  and rebranded (`window.AIEFE_MODULES`, `window.AIEFEProgress`,
  `aiefe-progress` localStorage key) — structure only, no content reused.
- **CI (`.github/workflows/ci.yml`) and `scripts/local_check.sh`**
  copied from `ai-security-for-everyone` and adapted.
- **Homepage (`index.html`) and roadmap
  (`docs/curriculum/index.html`) built from day one**, showing Chapters
  1-2 live and Chapters 3-13 as planned.
- **NOT pushed to GitHub. No remote added.** Local `git commit` only,
  per the task's explicit instruction — this is a brand-new course
  whose positioning hasn't been reviewed by a human yet.
- **Chapter 1 ("The LLM Engineering Stack") is built and live** — the
  reference chapter. See `quality-audits/chapter-01-audit.md`.
- **Chapter 2 ("System Design for LLM-Powered Features") is built and
  live** — completes Module 1, including Module 1's real L1 Guided
  project (Chapter 1 diagnosed an existing system; Chapter 2's project
  designs a new one from a business requirement). See
  `quality-audits/chapter-02-audit.md`.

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
- **Do not mass-build multiple chapters in one pass** — one chapter at a
  time, validated before scaling, is this course's own standing
  discipline, inherited from every sibling TechNaom course. Module 1
  (Chapters 1-2) was built as two separate, validated sessions, not one.
- **Check every fictional org against the running exclusion list before
  naming a new one** — see `quality-audits/chapter-02-audit.md`'s
  exclusion-check section for the full list across this repo and
  `ai-security-for-everyone`, and extend it (don't restart it) for every
  new chapter.

## Current task

**Discovery, curriculum map, repo scaffold, and Chapters 1-2 are
complete — Module 1 is fully shipped.** Chapter 3, "Prompt Engineering
as Software" (starting Module 2), is the next chapter to build. See
`PROJECT_STATE.md`'s "Next Recommended Task" section for detailed,
session-specific build notes (what Chapter 2 already sketched at the
design level that Chapter 3 should build out in full, what to leave for
Chapter 4 instead, the current fictional-org exclusion list, and the
Ollama/citation re-verification discipline to repeat).

## Next task after that

Once Chapter 3 ships: **Chapter 4, "Structured Output and Tool-Calling
Contracts"** — completes Module 2, and is where the tool-calling
contract design only briefly touched in Chapter 2 (strict-mode schemas)
gets real depth: designing the actual contract shape, validation, and
downstream reliability. One chapter at a time, validated before
scaling.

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
