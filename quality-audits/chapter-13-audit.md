# Chapter 13 Audit: Capstone: Architecting and Shipping a Production LLM System

Chapter 13 is the course's final chapter, opening and completing Module 6
(Capstone) — a genuine module boundary from Module 5, not a continuation.
This audit covers Chapter 13's own build, then a separate whole-repo
"course complete" validation pass (Part 2 below), per
`PROJECT_STATE.md`'s "Next Recommended Task" section for this session.

## What this chapter is, and isn't

Chapter 13 does not teach a thirteenth production discipline. It teaches
the composition judgment that sits above Chapters 2, 5, 8, 9, 10, 11, and
12's own already-built methods: given one new business problem, which of
those methods does the system actually need, at what depth, and how do
they combine. The lesson is framed as a case-study walkthrough (Ombervale
Freight & Logistics bringing two contrasting LLM feature requests to the
same architect on the same afternoon), not as an eleventh new production
incident — deliberately, since this chapter isn't teaching an eleventh
new failure mode the way Chapters 1-12 each did.

The core teaching artifact is a real, tested Python function,
`compose_production_methods()`, that takes five real system-profile facts
(user_facing, traffic, real_time, reversibility, multi_step) and returns
a "full"/"light" depth decision for each of Chapters 5, 8, 9, 10, 11, and
12's own disciplines — with Chapter 2's Design-Review Method treated as
having no depth dial, applying in full to every system regardless. The
function is walked through three times in the lesson (QueueNote:
all-light; StatusLine: all-full; a third, deliberately mixed
fraud-review case) specifically to avoid teaching a false "internal
versus customer-facing" binary — the lesson explicitly names and guards
against that exact shortcut.

## L4 artifact-shape decision, with reasoning

`docs/curriculum/CURRICULUM_MAP.md`'s Projects section names the L4 tier
plainly: "design and defend a complete production LLM system for a
realistic business problem; business problem only" — a genuine escalation
from L1-L3, which each provided at least a partial scaffold or a fully
provided pipeline. `quality-audits/chapter-07-audit.md`'s "Module 3
assessment decision" section flagged exactly this shape (a structurally
novel artifact with no existing tooling built for it) as a reason to
deliberately choose a shape rather than default into the existing
`starter.py`/`solution.py`/`RUBRIC.md` pattern out of habit.

**Decision: a deliberate hybrid**, not a full deferral and not an
unmodified reuse of the scaffold pattern:

- **The core deliverable is a written design document**
  (`DESIGN_DOCUMENT_TEMPLATE.md`, filled in against
  `solution/SOLUTION_DESIGN_DOCUMENT.md`), closer to Module 2's own
  written-exam precedent (self-graded, qualitative, checked against a
  reference response and a rubric) than to a scored Python exercise —
  because most of what a real L4 response actually contains (a
  job-to-be-done sentence, an architecture-decision justification, six
  chapter-specific plans per component) has no fixture data a script
  could grade objectively, the same reasoning Chapter 7's own audit used
  to justify a different shape for Module 3's assessment.
- **A real, mechanically-checkable piece still exists**, and is checked
  by `self_check.py`: every required section is present, and — the
  genuinely load-bearing check — whether the `depths` dict a learner
  declares for each component is arithmetically consistent with the
  `profile` dict they declared for that same component, using this
  chapter's own `compose_production_methods()`, reused directly rather
  than reimplemented. This is real, tested code (`project/solution.py`
  runs it against the reference document and passes), not a token
  gesture toward the scaffold pattern — it's the one part of an L4
  response that genuinely has an objectively correct answer once a
  learner has stated their own profile facts.
- **Why not a full written-exam deferral, the way Module 3's assessment
  was deferred**: Module 3's deferral reasoning was specifically that no
  tooling existed yet for a "build-and-run a harness against a fixture
  pipeline" shape. Chapter 13's L4 shape isn't structurally novel in the
  same way — Module 2's written-exam pattern already exists and fits
  most of this document directly. Deferring it would also leave the
  course's own final chapter without its stated Module 6 assessment,
  which the "course complete" bar this session is explicitly checking
  against requires.
- **Why not the unmodified `starter.py`/structural-self-check pattern**:
  every prior project's structural self-check graded a filled-in Python
  script's function-call results against fixture data the chapter
  provided. Here, there is no fixture pipeline — the "fixture" is the
  business problem statement itself, and most of the graded content is
  prose reasoning a script cannot evaluate. Forcing this into a pure
  Python-script shape would have meant either fabricating fixture data
  that doesn't reflect the L4 tier's own "business problem only" scope,
  or grading only the thin mechanical slice (profile arithmetic) and
  calling that a complete capstone assessment, which it plainly isn't.

The result: `RUBRIC.md`'s six criteria split cleanly along this same
line — one criterion is 100% mechanically checked (Criterion 2's
depths-follow-from-profile arithmetic, via `self_check.py`), and the
other five are qualitative, graded against a real reference response the
same way Module 2's written exam is graded against its own answer key.

## Fictional-org exclusion check, extending the running list

Checked against every org already used in this repo (Chapters 1-12) and
`ai-security-for-everyone`'s own exclusion list, per
`quality-audits/chapter-12-audit.md`'s full running list (not
reproduced here in full — see that file for the complete Chapters 1-11
and `ai-security-for-everyone` enumeration), extended with Chapter 12's
own 12 new orgs: Thorncastle Digital Commerce/TicketFlow; Galewood
Freight Solutions/DispatchNote; Foxhaven Municipal Court System,
Wrensdale Retail Analytics, Calderleigh Home Insurance, Marlowfield
Manufacturing, Sorrelfield Grain Traders, Nettlebrook Community Bank,
Amberglass Optical Retailers, Hollowmere Legal Partners; Thistlecombe
Regional Health Network/IntakeNote; Faircross Multi-Region Retail
Holdings/OpsBrief.

**New names introduced this session**, checked against the full
compiled word-root set from both lists (every existing org name's own
distinctive root word, checked for zero overlap before use):

- **Ombervale Freight & Logistics** (lesson case-study org; features
  QueueNote and StatusLine)
- **Larchgate Payments Network** (exercises; features DisputeNote and
  FraudReview)
- **Milbrandt Genomics Labs, Copperlark Home Energy Cooperative,
  Vesperfield Talent Recruiting, Thrumley Regional Utilities Commission,
  Kestwick Agricultural Exchange, Pellucid Cloud Storage, Nordkeep
  Fisheries Cooperative, Ashenvale Home Warranty** (practice bank, 8
  orgs)
- **Emberlyn Regional Transit Authority** (project; features CommuteNote
  and MaintainNote)

**11 new fictional orgs used this session** — deliberately fewer than
Chapter 12's own 12, per this session's own scope decision: the L4
project needed only one substantial business problem (Emberlyn, with two
contrasting components), not eleven-plus small scenarios, since the
capstone's own point is depth on a genuinely realistic, multi-component
system rather than breadth across many small ones. Exercises and
practice still used a full org each (Larchgate) and a full 8-org bank
respectively, matching every prior chapter's own format bar, so the
overall count landed close to Chapter 12's without being padded — the
project itself is the place this session's org count is deliberately
smaller than a typical chapter's.

## Source verification, done honestly

Every external source cited in `lesson.html` was fetched and read live
this session, on **2026-08-22**, none reused from a prior chapter's
citation set without re-verifying. This chapter's own sources
deliberately lean architectural/synthesis-level rather than narrowly
technical, per this session's own handoff brief:

| # | Source | Verified live this session |
|---|--------|------------------------------|
| 1 | Michael Nygard / Cognitect, *Documenting Architecture Decisions* | Fetched and read live, clean. Original, independent (non-vendor) source for treating an architecture decision's own reasoning as a durable, written artifact — direct grounding for this chapter's own project requiring a written, defended design document. |
| 2 | AWS Prescriptive Guidance, *Architectural decision record process* | Fetched and read live, clean. Names the minimum real content an ADR needs (context, decision, consequences) and that it should focus on "the reason for the decision rather than how the team implemented it" — direct precedent for `RUBRIC.md`'s own emphasis on justified reasoning over label-matching. |
| 3 | Google Cloud Architecture Framework, *Reliability* | Original `cloud.google.com` URL returned an HTTP 301 to `docs.cloud.google.com` — followed and disclosed in-text, not masked. Fetched and read live at the redirected URL, clean. Grounds this chapter's own "a system's real exposure, not a uniform bar, should set its depth" argument. |
| 4 | Martin Fowler, *Software Architecture Guide* | Fetched and read live, clean. Ralph Johnson's "architecture is about the important stuff, whatever that is" definition grounds this chapter's own claim that composition is a per-system judgment call, not a fixed checklist. |
| 5 | AWS Well-Architected Framework, *The pillars of the framework* | Fetched and read live, clean. A second, independent vendor implementation of the same multi-axis trade-off idea this chapter's own six-row composition function applies — cited alongside Google Cloud and an independent (Cognitect) source for balance. |

No dead links, bot-gates, or unparseable fetches this session — the one
redirect (source 3) was followed and disclosed rather than silently
resolved. Four independent origins (an independent consultancy source,
two different major cloud vendors, and one independent, non-vendor blog
post) rather than any single vendor's framework presented as the general
pattern, matching every prior chapter's own vendor-neutrality discipline.

## Live Ollama test, honestly assessed

`curl -m 8 http://localhost:11434/api/tags` responded normally this
session, confirming the installed model (`llama3.2:latest`).

This chapter has genuinely less natural fit for a live test than
Chapters 8-12 each had — there's no new logging function, tracing
function, retry function, or alert function of its own to build and run
against a real model call the way each of those chapters did. What
**does** genuinely fit, and what this session did for real: two of the
lesson's own worked-example calls (QueueNote's dispatcher query,
StatusLine's delivery-status draft) were run for real against
`llama3.2:latest`, timed, and the real results fed back into an honest
finding — QueueNote's own measured latency (32,341.9ms, dominated by a
26,226.8ms cold model reload) was actually *worse* than StatusLine's
(7,582.8ms, running warm), and the composition method's decision does
not change because of it. This is disclosed in the lesson's own "A Note
on This Chapter's Live Ollama Test" section as the chapter's real
finding, not a forced or artificial test — it's the one place a live
call could concretely demonstrate this chapter's actual thesis (the
composition decision tracks a system's real shape, not its raw measured
number) rather than just confirming Ollama responds.

## Registration-staleness check, all four locations

Checked independently this session, before Chapter 13's own entries were
added:

- `assets/chapters-data.js` — Chapter 13's `id`/`num`/`title`/
  `description` entries already existed (scaffolded ahead of time, per
  this repo's own convention), but had **no `path` entry** — the exact
  gap Chapter 5's own session first found and Chapter 6's session fixed,
  now recurring in a genuinely new form for a scaffolded-but-unbuilt
  module rather than a shipped-but-unregistered chapter. Fixed this
  session.
- `index.html` — hero-stats block read "12 of 13 chapters live" / "5 of
  6 modules complete" and the "All Chapters" intro paragraph described
  only Chapters 1-12 as live with Chapter 13 "scaffolded... ships in a
  later session." Both fixed this session.
- `docs/curriculum/index.html` — Chapter 13's own chapter card read
  "Chapter 13 — Soon" with no `href`, and the separate `<p class="lede">`
  summary paragraph described only Chapters 1-12 as live. Both fixed
  this session.
- `README.md` — "Current status" section read "Chapters 1-12 are live"
  and described Chapter 13 as "scoped... but not yet built." Fixed this
  session.

**All four locations had a real, genuine gap this session** — the
expected state for the chapter that opens a new module and requires a
fresh `path` entry, not a surprise given this repo's own established
pattern (every module-opening chapter's scaffolded entry needs its
`path` added once the chapter is actually built).

## Part 2: Whole-repo "course complete" validation pass

Run after Chapter 13's own build and registration, per this session's
own handoff brief — the point at which "Chapter 13 is built" and "the
course is complete" are genuinely different claims that both need
checking, not assumed to be the same thing.

### 1. All four registration locations, every chapter 1-13

Re-checked `assets/chapters-data.js`, `index.html` (hero-stats +
intro), `docs/curriculum/index.html` (chapter cards + lede), and
`README.md` (status section) for every chapter 1-13 together, not just
Chapter 13's own newest entry:

- `assets/chapters-data.js` — all 13 chapters have a real `path` entry
  pointing at an existing `lesson.html`; Module 2's `examPath` correctly
  points at the written exam; Modules 4, 5, and 6 correctly have
  `examPath: null` (Modules 4 and 5's own assessments live in
  `assessments/module-assessments/`, not as a per-module written exam;
  Module 6's own assessment is Chapter 13's own `project/`, not a
  separate exam file).
- `index.html` — hero stats now correctly read "13 of 13 chapters live"
  / "6 of 6 modules complete"; the "All Chapters" intro paragraph
  correctly names all six modules as complete, including Module 6.
- `docs/curriculum/index.html` — all 13 chapter cards read "— Live" with
  a real `href`; the separate lede paragraph correctly names all six
  modules complete.
- `README.md` — "Current status" correctly reads "All 13 of 13 chapters
  are live — the course is complete," naming all six modules.

### 2. `scripts/local_check.sh`, whole repo

Ran clean, all 6 checks, across the entire repo (all 13 chapters'
`exercises/solution.py`, `practice/solution.py`, and
`project/solution.py`, including Chapter 13's own `project/solution.py`,
which runs this chapter's `self_check.py` against the reference design
document rather than holding the reference response itself — see the
"L4 artifact-shape decision" section above for why). See this audit's
closing summary for the exact run output.

### 3. Cross-link / forward-pointer spot-check

Searched every chapter's `lesson.html` and every `quality-audits/*.md`
file for "next chapter," "Chapter 13 will," "not yet built," "13
chapters planned," and similar forward-pointer language that would now
be stale with Chapter 13 shipped and no Chapter 14 to come. Found no
stale forward-pointers inside any chapter's own lesson content — no
Chapters 1-12 lesson ever named "Chapter 13" or "the next chapter" as a
forward pointer inside its own teaching content (each chapter's own
"boundary" section names what the *next* chapter covers only in terms
of the discipline, e.g. Chapter 11 naming observability as "Chapter
12's job," which remains accurate, not stale, since Chapter 12 did in
fact become the observability chapter). The only "next chapter" /
"not yet built" language found anywhere in the repo is inside
`PROJECT_STATE.md`'s own historical session-by-session record (accurate
as a record of what was true when written) and this session's own
"Next Recommended Task" section (rewritten below to reflect course
completion, not describing a future chapter that no longer exists).

### 4. Modules and project tiers, genuinely complete

Cross-checked against `docs/curriculum/CURRICULUM_MAP.md`'s own promises:

- **Module 1** (Chapters 1-2, concept + architecture-design exercise) —
  complete.
- **Module 2** (Chapters 3-4, prompt-versioning + contract-design exam)
  — complete, including the written exam.
- **Module 3** (Chapters 5-7, build-and-run an evaluation harness) —
  Chapters 5-7 complete; the module's own combined "build-and-run"
  assessment remains the one deliberate, disclosed deferral in this
  repo (see `quality-audits/chapter-07-audit.md`), not a gap this
  session introduces or is scoped to close.
- **Module 4** (Chapters 8-10, applied cost/latency/reliability
  engineering exercise) — complete, including its own combined
  assessment.
- **Module 5** (Chapters 11-12, deployment-plan + observability-
  instrumentation review) — complete, including its own combined
  assessment.
- **Module 6** (Chapter 13, capstone rubric / architecture challenge,
  Level 4) — complete this session: Chapter 13 itself, plus its own L4
  project serving as Module 6's stated single assessment.
- **Project tiers L1-L4** — L1 (ships after Ch. 2, Chapter 2's own
  project), L2 (ships after Ch. 7, Chapter 7's own project, partial
  scaffold), L3 (ships after Ch. 12, Chapter 12's own project, no
  scaffold), and L4 (Chapter 13's own project, business problem only,
  no scaffold) are all present and each matches its own tier's stated
  scope in `CURRICULUM_MAP.md`'s Projects section.

Module 3's own combined assessment is the one honestly disclosed,
still-open item in the entire course — not newly discovered this
session, not blocking "13 of 13 chapters complete," and not something
this session is scoped to resolve (see `PROJECT_STATE.md`'s own
"Pending / Not Started" section, carried forward unchanged).

### 5. Whole-repo validation summary

**The course is complete: 13 of 13 chapters, 6 of 6 modules.** All four
registration-staleness locations are current for every chapter.
`scripts/local_check.sh` passes all 6 checks clean across the entire
repo. No stale chapter-to-chapter cross-links or "N chapters planned"
language remain inside any lesson's own content. Every module and every
project tier promised by `CURRICULUM_MAP.md` is genuinely present and
built to the depth that map describes, with the single, previously
disclosed exception of Module 3's own combined assessment (deferred, not
missing by oversight — a decision made and documented three chapters
ago, not a new gap this session surfaces). `PROJECT_STATE.md` and
`AI_HANDOFF.md` are both updated to reflect course completion, including
replacing the "Next Recommended Task" section with a closing status
appropriate for a finished course rather than a pointer to a chapter
that no longer exists.
