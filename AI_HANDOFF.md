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

## Current state (as of 2026-08-22)

**Read `PROJECT_STATE.md` for the authoritative, up-to-date status.**
Short version: **Discovery, curriculum map, full repo scaffold, and
Chapters 1-12 are complete — Module 1, Module 2, Module 3 (Chapters 5-7),
Module 4 (Chapters 8-10, Production Engineering: Cost, Latency,
Reliability), and Module 5 (Chapters 11-12, Shipping and Operating LLM
Systems) are all fully shipped**, including Module 2's combined written
exam, Module 4's own combined applied exercise, and Module 5's own
combined deployment-plan-plus-observability-instrumentation-review
assessment. This repo builds one chapter at a time, validated before
scaling, per the TechNaom master workflow. Chapter 13 (Module 6: the
capstone, the final chapter of the course) is intentionally NOT built
yet.

- Directory skeleton (`.gitkeep` in every not-yet-built chapter
  directory from the start — the bootstrap bug found in two prior
  sibling courses, where an empty dir's `.gitkeep` gets missed and CI's
  structure-check catches it on the first real run, is avoided here by
  starting with it in place; `.gitkeep` was removed from
  `chapters/chapter-02-*/` through `chapters/chapter-04-*/` once each
  had real content), `docs/curriculum/CURRICULUM_MAP.md`,
  `docs/discovery-notes.md`, `docs/course-architecture.md`, `README.md`,
  this file, `PROJECT_STATE.md`, `LICENSE`/`LICENSE-CONTENT`,
  `CONTRIBUTING.md`, `CHANGELOG.md`.
- `templates/` and shared `assets/` copied from `ai-security-for-everyone`
  and rebranded (`window.AIEFE_MODULES`, `window.AIEFEProgress`,
  `aiefe-progress` localStorage key) — structure only, no content reused.
- **CI (`.github/workflows/ci.yml`) and `scripts/local_check.sh`**
  copied from `ai-security-for-everyone` and adapted.
- **Homepage (`index.html`) and roadmap
  (`docs/curriculum/index.html`) built from day one**, showing Chapters
  1-3 live and Chapters 4-13 as planned.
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
- **Chapter 3 ("Prompt Engineering as Software") is built and live** —
  starts Module 2. Resumed from an earlier, interrupted session:
  `lesson.html`, `quiz.html`, and `exercises/` were already complete and
  were reviewed (not rewritten) this session; `practice/`, a full
  `project/` (built from scratch), and `interview-questions.md`/`.html`
  were built fresh this session. Teaches treating a prompt as a
  versioned software artifact, structured composition over one string,
  prompt/code separation, a human-scale before/after check, diff review,
  and a repeatable six-step prompt-change workflow. See
  `quality-audits/chapter-03-audit.md`.
- **Chapter 4 ("Structured Output and Tool-Calling Contracts") is built
  and live** — completes Module 2, built fresh in one pass this session.
  Hook: Gladstone Benefits' "BenefitsBot" — a tool schema correctly
  widened to allow a new dependent-relationship enum value, while a
  separately-owned downstream system silently defaulted any value it
  didn't recognize instead of validating and rejecting it, with no
  attacker and no model bug. Teaches JSON schema design and strict mode,
  tool-calling contract shape and dispatcher validation, the
  schema-valid-versus-correct distinction (this chapter's central
  finding), bounded retry-with-feedback for malformed output, and
  versioning the contract itself as a direct reuse of Chapter 3's
  discipline. Also builds Module 2's combined written exam
  (`assessments/written-exams/module-2-prompt-versioning-and-contract-design-exam.md`/`.html`),
  the two-chapter assessment Chapter 3's own audit explicitly deferred
  rather than dropped. See `quality-audits/chapter-04-audit.md`.
- **Chapter 5 ("Building an Evaluation Harness") is built and live** —
  starts Module 3, built fresh this session including a background-agent
  pass that filled in `practice/` and `project/` (found missing from an
  earlier partial build of this chapter — `lesson.html`, `quiz.html`,
  `exercises/`, and `interview-questions.*` were already complete and
  were validated, not rewritten). Hook: Sable Ridge Insurance's
  "ClaimScribe" — a prompt change regresses silently across the real
  claim distribution after only a four-sample eyeball check, because
  nobody had a golden set covering the actual case mix. Teaches a
  curated golden set built from real production traffic, deterministic
  vs. non-deterministic (LLM-as-judge) scoring, smoke-test-vs-real-eval,
  a swappable model-under-test interface, golden-set versioning, and
  persisted run history. Explicitly builds on Chapter 3's before/after
  check and Chapter 4's schema-valid-vs-correct finding rather than
  re-deriving either.
- **Chapter 6 ("LLM-as-Judge and Human-in-the-Loop Evaluation") is built
  and live** — continues Module 3, built fresh this session. Hook:
  Cascadeworks Software's "TicketRecap" — a correctly-built Chapter
  5-style harness reports a perfect score right after a prompt change,
  because the free-text summary field it scored had no scoring method
  at all (not a coverage gap like Chapter 5's Sable Ridge hook — a
  structural scoring gap), so the change's real quality regression was
  invisible to it. Explicitly resolves the exact gap Chapter 5's own
  lesson named and left open. Teaches anchored rubric design, judge-
  model choice, all four documented judge failure modes (self-
  preference, position, verbosity, drift), calibrating a judge against
  real human labels with a stated trust bar, and a cost-aware
  human-in-the-loop sampling/escalation policy for when a judge still
  isn't enough — plus an explicit contrast of all four evaluation
  mechanisms this course now teaches (Chapter 3's before/after check,
  Chapter 5's harness, this chapter's judge, this chapter's human
  review) at their real cost/scale trade-offs. Also fixed a real,
  pre-existing gap found this session: `assets/chapters-data.js` was
  missing Chapter 5's `path` entirely, leaving it unreachable from site
  navigation since it shipped — fixed alongside Chapter 6's own
  registration. See `quality-audits/chapter-06-audit.md`.
- **Chapter 7 ("Regression Testing LLM Pipelines") is built and live** —
  completes Module 3, built fresh this session. Hook: Harrowgate
  Systems' "ReleaseNote" — a correctly-built Chapter 5-style harness and
  a correctly-calibrated Chapter 6-style judge both scored a prompt
  change accurately, and a real 17-point regression shipped anyway,
  because the gate compared the judge's score to a fixed absolute floor
  (60/100, set a year earlier) instead of the field's actual prior
  baseline (88/100) — 71/100 cleared the floor and merged automatically.
  A third, distinct failure shape from Chapter 5's coverage gap and
  Chapter 6's structural scoring gap: a comparison-target gap. Teaches
  the precise definition of a regression (a drop against the last
  known-good baseline, not any score below a fixed floor), per-field
  threshold design (zero tolerance for deterministic fields, a
  tolerance band for judge-scored fields) instead of one global number,
  a merge-blocking CI-for-prompts gate that blocks a deterministic
  regression automatically but only blocks a judge-scored regression at
  high judge confidence — routing low-confidence judge regressions to
  Chapter 6's human-review policy instead of guessing — and
  baseline-update hygiene (update only on acceptance, never
  automatically). Explicitly closes Module 3's stated purpose ("catch
  regressions before users do"). Also fixed a real, pre-existing gap
  found this session: `index.html`'s hero-stats block and "All
  Chapters" intro paragraph were stale since before Chapter 5 shipped
  (still reading "4 of 13 chapters live") — fixed alongside Chapter 7's
  own registration. Module 3's combined "build-and-run" assessment was
  evaluated and explicitly deferred this session, not built — see
  `quality-audits/chapter-07-audit.md`'s "Module 3 assessment decision"
  section. See `quality-audits/chapter-07-audit.md`.
- **Chapter 8 ("Cost Engineering: Tokens, Caching, and Model Routing") is
  built and live** — starts Module 4 (Production Engineering: Cost,
  Latency, Reliability), built fresh this session. A module boundary,
  not just a chapter boundary: does not depend on Module 3's evaluation-
  harness/judge/regression-gate content directly (a genuinely different
  subject, cost rather than correctness), though it notes Chapter 7's
  baseline-comparison regression concept as optional, non-required
  context for a future cost-regression check. Hook: Kettleford
  Analytics' "InsightLoop" — a dashboard chat assistant that answers
  every question correctly and still quadruples its bill, root-caused
  not to one bug but to three individually-reasonable decisions
  compounding: a system prompt resent uncached on every call, full
  conversation history resent on every turn, and every question routed
  to the same frontier-tier model with no routing logic at all. A
  genuinely new production-failure shape distinct from every Chapters
  1-7 hook — a cost story, not a correctness story. Teaches what
  actually drives spend and per-request cost measurement instead of
  guessing from a monthly bill; exact-match caching (safe, textual-only)
  versus semantic caching (catches more, at a real, disclosed accuracy
  risk); classifier-based versus cascade model routing, and an honest
  treatment of "deciding what a task needs" as a genuinely hard,
  unsolved classification problem. Grounded in real, live-fetched
  pricing from both OpenAI and Anthropic, fetch date 2026-08-22,
  disclosed directly in the lesson text. Used the tokenizer-library
  fallback (`tiktoken`, computed for real this session against fixed
  prompt strings) instead of a fabricated cost simulation, since
  Ollama's `/api/chat` was still unreachable this session (same result
  as every prior chapter). See `quality-audits/chapter-08-audit.md`.
- **Chapter 9 ("Latency Engineering: Streaming, Batching, and
  Parallelism") is built and live** — continues Module 4, built fresh
  this session. Not a module boundary: builds directly on Chapter 8 by
  opening with cost and latency named as separate, independently
  measurable failure axes (a feature can be cheap and slow, expensive and
  fast, or any combination), rather than re-deriving Chapter 8's cost
  argument. Hook: Verdigris Health Systems' "TriagePath" — a telehealth
  intake tool where nurses' "it hangs" complaints during a surge were
  misdiagnosed as a concurrency problem (engineering added more server
  workers) when the real causes were a genuinely sequential three-step
  pipeline (extract symptoms, then classify urgency, then draft a
  summary — each step needing the previous step's real output, so no
  amount of added concurrency shortens one patient's own wait) plus a
  missing streaming layer (nothing shown until the entire pipeline and
  full summary finished). A genuinely new production-failure shape
  distinct from every Chapters 1-8 hook — a latency story, not a cost or
  correctness story. Teaches time-to-first-token versus time-to-last-
  token as two genuinely different, separately measurable numbers; what
  streaming fixes (perceived responsiveness) and doesn't (total
  generation time); the real throughput-versus-individual-wait trade-off
  in batching, distinguishing explicit asynchronous batch APIs from
  invisible serving-layer batching; and where a pipeline's own real data
  dependencies cap how much parallelism can help, regardless of available
  compute. **Got a real, live-measured time-to-first-token from Ollama
  this session — the first chapter in this course to do so**: a genuine
  cold-start result (57.195s to first token, confirmed by
  `load_duration` to be almost entirely model-load time) disclosed
  honestly alongside warm results (TTFT 0.516s-1.166s staying roughly
  flat across very different response lengths, while TTLT scaled
  directly with output length up to 20.306s). See
  `quality-audits/chapter-09-audit.md`.
- **Chapter 10 ("Reliability Engineering: Retries, Fallbacks, and
  Circuit Breakers") is built and live — completes Module 4**, built
  fresh this session. Not a module boundary: builds directly on Chapters
  8 and 9 by opening with reliability named as a third, differently-
  shaped axis (not a per-request measurement like cost or TTFT/TTLT, but
  what a system does when some of its requests fail — a system can be
  cheap, fast, and down, all at once). Hook: Pikeman Freight
  Underwriters' "BindLine" — a live-call insurance-binder drafting tool
  whose immediate, unlimited, uncoordinated retry logic turned a brief
  real provider-side partial degradation into a much longer visible
  outage for ~40 concurrent broker sessions, because retries compounded
  the provider's own overload and no shared circuit breaker ever stopped
  any session from independently retrying into the same ongoing
  incident. Teaches retryable-vs-not classification, exponential backoff
  with jitter, honest fallback design (secondary model, cached/degraded
  response, or clear failure, each with a real trade-off and required
  disclosure), and circuit-breaker state-machine mechanics
  (Closed/Open/Half-Open). All three core code examples were written and
  tested for real against multiple scenarios before being written into
  the lesson. **Ran a genuinely different kind of live Ollama test than
  any prior chapter**: deliberately induced two real deterministic
  failures (invalid model: 404 in 0.014s; malformed body: 400 in
  <0.001s) and observed one genuinely variable transient-shaped case (a
  valid request that timed out repeatedly before succeeding at 74.061s
  in a later process, then a 1.988s warm call), disclosed honestly.
  **Made the real Module 4 combined-assessment decision this session**:
  built a real, deliberately smaller-than-a-chapter artifact
  (`assessments/module-assessments/module-4-cost-latency-reliability-
  engineering-exercise/`) rather than deferring — the artifact shape
  wasn't novel, unlike Module 3's, since it reuses Chapters 8/9/10's own
  decision functions plus one genuinely new cross-axis prioritization
  task. Found and fixed two real, previously-undetected staleness gaps:
  `docs/curriculum/index.html`'s own lede paragraph and `README.md`'s
  entirely-unchecked "Current status" section. See
  `quality-audits/chapter-10-audit.md`.
- **Chapter 11 ("Deployment Patterns for LLM Applications") is built and
  live — starts Module 5 (Shipping and Operating LLM Systems)**, built
  fresh this session. A genuine module boundary, not a continuation of
  Module 4: opens by naming how a *change* reaches production as a
  subject distinct from Chapters 8-10's steady-state cost/latency/
  reliability concerns, with a brief, honest connecting note (a canary
  that rolls back on a Chapter-10-style reliability signal) rather than
  rebuilding Chapter 7's regression-testing or Chapter 10's reliability
  arguments under a new name. Hook: Hartwell Sports Media's "RecapCast"
  — a shortened live-broadcast recap template shipped to all twelve
  regional feeds at once, with no shadow or canary stage, whose new
  truncation logic broke on team-abbreviation periods and garbled the
  on-screen overlay for real viewers, then took extra time to fully roll
  back because the per-region routing map had been quietly consolidated
  into the same config file as the recap template, so reverting the
  template alone didn't restore everything that had changed — and the
  already-aired garbled overlay itself couldn't be undone by any revert.
  Teaches shadow deployment, canary rollout with a real promotion/
  rollback decision rule (a minimum sample size, real error-rate and
  latency-regression ceilings against a baseline, and "hold" as a
  first-class outcome), rollback design (a real pre-declared trigger,
  rollback speed, and what state actually restores versus what can
  never be undone), and config-vs-code separation. Ran a live Ollama
  test honestly scoped to this chapter's own subject: simulated the
  canary's promote/rollback decision against real measured latency
  numbers from two differently-configured request slices (a genuine
  ~2.1x latency increase, correctly producing a "hold" decision because
  n=5 real calls per slice is too small a sample to trust). All four
  registration-staleness locations were checked and found already
  current this session — no fix needed, a genuinely different result
  from Chapter 10's session. See `quality-audits/chapter-11-audit.md`.
- **Chapter 12 ("Observability for LLM Systems") is built and live —
  completes Module 5**, built fresh this session. Continues Module 5
  directly from Chapter 11, not a module boundary: opens by naming
  observability (seeing what a *live* system is actually doing) as the
  second half of Module 5's own purpose. Hook: Thorncastle Digital
  Commerce's "TicketFlow" — a three-step support-ticket pipeline (extract
  intent, look up account context, draft reply) where a silent backend
  schema change caused the account-context step to quietly return
  truncated data without ever erroring, degrading reply quality for
  roughly forty hours before a human (not any monitor) noticed an
  escalation spike, then six more hours of manual, unconnected log replay
  across three services to localize the cause, because logs were flat
  unstructured text with no schema, no version info, and no request ID
  tying the steps together. Teaches structured logging (a real schema —
  prompt version, model version, latency, cost, status, a bounded output
  excerpt, a request ID), distributed tracing across a multi-step
  pipeline (per-step spans correlated by request ID, plus a real
  span-ordering consistency check), and predictive monitors built on a
  real trend rather than only a point-in-time threshold — explicitly
  distinguished from Chapter 5's evaluation harness and Chapters 8-9's
  cost/latency measurement, with one honest connecting note (Chapter 11's
  canary rule needs the real signals this chapter's logging/tracing
  produce). Ran a live Ollama test that fit this chapter's subject
  directly: wrapped one real `/api/chat` call in a structured log entry
  (every schema field correctly captured, including a genuine cold-reload
  detail) and traced a real 3-step pipeline (per-step spans summing
  exactly to the real total pipeline time, `draft_reply` alone 55% of
  it — a real localization finding). All four registration-staleness
  locations checked and found already current. **Made the real Module 5
  combined-assessment decision this session**: built (not deferred) a
  smaller-than-a-chapter artifact reusing Chapter 11's and Chapter 12's
  own decision functions plus one new cross-module prioritization task
  (`assessments/module-assessments/module-5-deployment-plan-and-
  observability-instrumentation-review/`). See
  `quality-audits/chapter-12-audit.md`.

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
  18-second timeout for eight straight sessions (Chapters 1-8), then
  succeeded for the first time during Chapter 9's session with a
  genuine, generous-timeout retry — a real cold-start (57.195s to first
  token) followed by fast warm calls (under 1.2s TTFT). Chapter 10's
  session found real variability within one session: two fast,
  deterministic real error responses (an invalid-model 404 in 0.014s, a
  malformed-body 400 in under 0.001s), plus a valid request that timed
  out repeatedly (0.05s/0.5s/15s/90s across a first process) before
  succeeding at 74.061s in a later process (a fresh cold reload per
  `load_duration`) and then completing warm in 1.988s. Chapter 11's own
  session found a clean, real ~2.1x latency difference between two
  differently-configured request slices (5 real calls each, no
  failures) — a genuinely different result again. Chapter 12's own
  session found the installed model needing a fresh reload on two
  isolated calls (45.08s and 38.76s total, dominated by 32-44s of
  `load_duration` each) but running fully warm across three consecutive
  calls of a traced pipeline moments later — yet another distinct
  pattern. `/api/tags` has worked every session. Re-check and disclose
  honestly every session, don't assume any prior session's hang,
  success, or variability will repeat without testing.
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
  (Chapters 1-2) was built as two separate, validated sessions; Chapter
  3 was a third, separate session (itself resumed mid-build once, per
  this discipline of not rushing to finish everything in one go).
- **Check every fictional org against the running exclusion list before
  naming a new one** — see the most recently built chapter's own
  `quality-audits/chapter-NN-audit.md` (currently
  `quality-audits/chapter-12-audit.md`) for the full, current list
  across this repo and `ai-security-for-everyone`, and extend it (don't
  restart it) for every new chapter. Each new chapter's audit
  reproduces the full list plus its own new orgs, so the next session
  only ever needs to read the latest one, not chain through every prior
  audit file.
- **When resuming a chapter that was left partially built by an earlier
  session, review the pre-existing content for real before treating it
  as done** — read it in full, check its fictional orgs against the
  exclusion list, re-verify its citations live, and check its
  cross-chapter positioning claims against the actual content of the
  chapters it says it builds on. Chapter 3's `lesson.html`/`quiz.html`/
  `exercises/` were left complete by an interrupted prior session; this
  session's own value-add was doing that verification honestly (and
  disclosing the one source that came back with a bot-protection 403,
  see `quality-audits/chapter-03-audit.md`) rather than assuming
  "reported complete" meant "verified."

## Current task

**Discovery, curriculum map, repo scaffold, and Chapters 1-12 are
complete — Module 1, Module 2, Module 3 (Chapters 5-7), Module 4
(Chapters 8-10, Production Engineering: Cost, Latency, Reliability), and
Module 5 (Chapters 11-12, Shipping and Operating LLM Systems) are all
fully shipped**, including Module 5's own combined assessment. Chapter
13, "Capstone: Architecting and Shipping a Production LLM System," is
the next and **final** chapter to build — it opens and completes Module
6 (Capstone), a genuine module boundary from Module 5, not a
continuation. See `PROJECT_STATE.md`'s "Next Recommended Task" section
for detailed, session-specific build notes: Module 6's assessment shape
("capstone rubric, architecture challenge, Level 4") is explicitly
different from every prior module's, the L4 project tier gives a
business problem only with no scaffold (a genuinely novel artifact
shape, closer to Chapter 7's own deferred-Module-3 precedent than to the
`starter.py`/`solution.py` pattern every other project has used); the
current fictional-org exclusion list; and a warning that the capstone
should apply Chapters 1-12's own already-built decision methods to one
new business problem, not re-teach any of them at chapter depth again.

Module 3's combined assessment ("build-and-run an evaluation harness
against a provided pipeline") was evaluated during Chapter 7's session
and **explicitly deferred, not built** — see
`quality-audits/chapter-07-audit.md`'s "Module 3 assessment decision"
section for the full reasoning and a concrete recommended artifact
shape for whichever future session picks it up. It does not block
Chapter 13 or the capstone's own work.

Module 4's combined assessment ("applied cost/latency/reliability
engineering exercise") was evaluated during Chapter 10's session and
**built, not deferred** — see
`quality-audits/chapter-10-audit.md`'s "Module 4 combined-assessment
decision" section for the full reasoning (the artifact shape wasn't
novel, unlike Module 3's, so a full deferral wasn't justified; a full
second chapter-sized project wasn't the right scope either, so a
deliberately smaller, synthesis-focused artifact was built instead) and
`assessments/module-assessments/module-4-cost-latency-reliability-
engineering-exercise/` for the artifact itself.

Module 5's combined assessment ("deployment-plan + observability-
instrumentation review") was evaluated during Chapter 12's session and
**built, not deferred** — the same call as Module 4's, for the same
reason (the "plan + review" shape wasn't novel by the time both Chapters
11 and 12 existed) — see `quality-audits/chapter-12-audit.md`'s "Module 5
combined-assessment decision" section for the full reasoning and
`assessments/module-assessments/module-5-deployment-plan-and-
observability-instrumentation-review/` for the artifact itself.

## Next task after that

Chapter 13 is the last chapter of the entire course. Once it ships, run a
genuine **whole-repo, site-wide validation pass** — not just Chapter 13's
own local checks — before considering the course complete: every one of
the four registration-staleness locations checked for all 13 chapters
together, `scripts/local_check.sh` passing clean across the entire repo,
and a final, honest confirmation that all 6 modules and all 4 project
tiers (L1-L4) genuinely match what `docs/curriculum/CURRICULUM_MAP.md`
promises. See `PROJECT_STATE.md`'s "Next Recommended Task" section for
the full detail on why this whole-repo pass matters specifically at the
capstone boundary and shouldn't be skipped just because Chapter 13's own
files pass their own checks. One chapter at a time, validated before
scaling — the capstone doesn't get an exception to that discipline.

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
