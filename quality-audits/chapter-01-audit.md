# Chapter 1 Quality Audit: The LLM Engineering Stack

Self-audit, done honestly per the ecosystem's standing discipline
(named explicitly in `ai-security-for-everyone`'s own audits): call out
real gaps, don't self-certify.

## Structural checklist

- [x] Hook grounded in a concrete, realistic production failure
      (Northfield Logistics' Wayfinder: a well-intentioned prompt edit
      that broke a downstream JSON parser and tripled a day's model
      spend, with nothing malicious involved).
- [x] Core mental model stated in one carryable sentence ("an LLM
      feature is software with a nondeterministic, expensive,
      unversioned dependency") and unpacked word by word.
- [x] Six-layer framework given as a real, applicable checklist
      (Prompt/Interface, Evaluation, Cost/Latency, Reliability,
      Deployment, Observability), each with what it covers, what the
      hook got wrong, and which later chapter builds the real skill.
- [x] Full walkthrough table tracing the hook through all six layers
      (what was missing, what it would have caught) — mirrors the
      structural pattern `ai-security-for-everyone`'s Chapter 1 used for
      its own OWASP walkthrough.
- [x] Builder thought-process box (problem, assumption, what actually
      distinguishes production-readiness, why it matters before
      Chapter 2, working definition).
- [x] Points-to-remember recap.
- [x] 8 exercises (5 production-gear: evaluation-fix identification,
      cost arithmetic, reliability-control selection, deployment
      rollout selection, observability-monitor design), with a real,
      runnable, automated grader in `exercises/starter.py` /
      `solution.py` — `solution.py` scores 24/24.
- [x] 8 practice scenarios (2 explicit judgment calls with no single
      obvious keyword, 2 marked production-gear), automated grader,
      `solution.py` scores 8/8.
- [x] 8 interview questions across all 4 levels (2 each), each with a
      strong answer, red flag, follow-up, and what it proves.
- [x] A real, gradeable L1 Guided project (not a preview placeholder) —
      diagnose a third fictional system (BillBuddy/Alderwood Utilities)
      end to end, with a structural self-check harness and a
      5-criterion/20-point `RUBRIC.md`. `solution.py` passes the
      self-check and is argued to score 20/20 against the rubric.

## Source verification, done honestly

Every external source cited in `lesson.html` was checked for live
reachability during this chapter's validation pass (not trusted from
the original drafting pass):

| # | Source | Verified live this pass |
|---|--------|--------------------------|
| 1 | OpenAI, Prompt Engineering guide | HTTP 200, confirmed |
| 2 | OpenAI, Evals guide | HTTP 200, confirmed |
| 3 | WunderGraph, "Why your LLM bill exploded overnight" | HTTP 200, confirmed — **replaces an earlier citation to opsmeter.io, whose TLS certificate was found expired during this validation pass; see the in-text note in `lesson.html`'s Sources section** |
| 4 | Deepchecks, prompt-update production incidents | HTTP 200, confirmed |
| 5 | Anthropic, "Building Effective Agents" | HTTP 200, confirmed |
| 6 | PricePerToken, GPT-4.1 pricing (third-party aggregator) | HTTP 200, confirmed; OpenAI's own pricing page returned an HTTP 403 to this session's automated fetch, disclosed directly in the citation |

**This is a real, caught issue, not a hypothetical one**: source 3 was
originally opsmeter.io's "Token bloat" post. Re-verifying every citation
live during this audit (rather than assuming the drafting-pass fetch is
still valid) caught that the domain's TLS certificate had since expired
— `curl` timed out mid-handshake and `WebFetch` returned "certificate
has expired" directly. The citation was replaced with a freshly
searched-and-verified source (WunderGraph) documenting the identical
mechanism ("prompt bloat," tokens-per-request rising as the tell), and
the swap is disclosed in-text in the lesson's own Sources section, not
just here — matching the ecosystem's standing "don't silently
launder a citation fix" discipline.

## Live-model-testing disclosure

Stated directly in `lesson.html`'s own "A Note on This Chapter's
Live-Testing Limitation" section, not just here: Ollama's `/api/tags`
responded normally this session (one model installed,
`llama3.2:latest`), but `/api/chat` did not return within an 18-second
timeout on any attempt — consistent with the persistent hang every
sibling TechNaom course has independently reported in this sandbox.
Chapter 1 has no load-bearing dependency on this (its hook and project
are deterministic, no live model call required), and the lesson says so
explicitly rather than silently avoiding the topic. This is a real
constraint later chapters (5-7, which build a runnable eval harness)
will need to re-check and disclose honestly whatever the result is —
flagged here so it isn't forgotten.

## Honest gaps and limitations

- **The hook's specific transcript is illustrative, not observed.** The
  exact prompt diff and the specific "before/after" JSON failure shown
  in `lesson.html`'s code window are a carefully constructed, realistic
  illustration grounded in cited, independently reported real incidents
  (source 4 specifically documents a real reported case with the same
  shape: a short wording change causing a parse-failure spike within
  hours) — but Wayfinder itself is fictional and no live model call
  produced the shown transcript this session, consistent with the
  Ollama disclosure above. This is stated in the lesson text itself.
- **Cost figures use a third-party pricing aggregator, not the
  provider's own page.** OpenAI's own pricing page returned an HTTP 403
  to this session's automated fetch; PricePerToken's aggregator page
  was used instead and disclosed as such, with an explicit note that
  the *method* of computing cost-per-request (Exercise 4's arithmetic)
  is the actual teaching point, not any specific provider's exact
  current price, which changes over time.
- **This chapter does not yet have a companion written exam or
  architecture challenge in `assessments/`.** Per the curriculum map,
  Module 1's stated assessment type is "concept + architecture-design
  exercise" — Chapter 1's project satisfies the "concept" half; the
  "architecture-design" half is Chapter 2's stated job (designing a new
  feature's architecture from scratch), not yet built. This is a
  scoping note, not a Chapter 1 gap.
- **The project's grading is necessarily structural, not semantic**,
  because the task is intentionally open-ended (there's more than one
  defensible fix per gap) — `starter.py`'s self-check verifies
  completeness and well-formedness, and `RUBRIC.md` requires human (or
  self-) judgment for the substantive criteria. This mirrors
  `ai-security-for-everyone`'s own L1 project's validation approach,
  named explicitly in that course's `PROJECT_STATE.md` ("validated
  structurally since the task is intentionally open-ended") — not a
  shortcut unique to this chapter.
- **Six-layer stack terminology (L1-L6 vs. named IDs) is used
  inconsistently between `lesson.html` (numbered layers 1-6) and the
  exercises/practice/project (`STACK_LAYERS` dict with `L1`-`L6` keys)
  — this is intentional, not an oversight: the lesson teaches the
  layers by name and number for readability, while the code-graded
  artifacts need a compact, checkable ID. Confirmed both map to the
  identical six layers in the same order.

## Local validation run this session

```
bash scripts/local_check.sh < /dev/null
```

All 6 checks passed: required folders present; no placeholder text;
Python syntax clean; every `exercises/solution.py`,
`practice/solution.py`, and `project/solution.py` ran to completion with
a perfect score and no traceback; JS syntax valid and every
`chapters-data.js` path/examPath resolves; no likely secrets found.

**Link check**: a standalone Python link-walker (same approach as
`ai-security-for-everyone`'s course-wide sweep) scanned all 8 real
content HTML files this chapter shipped (`lesson.html`, `quiz.html`,
`exercises/index.html`, `practice/index.html`,
`interview-questions.html`, `project/index.html`, plus root
`index.html` and `docs/curriculum/index.html`) — **89 internal href/src
targets checked, 0 broken**.

## Overall assessment

Chapter 1 meets the ecosystem's reference-chapter bar: a strong,
realistic hook; a clear, carryable mental model; a working six-layer
framework applied end-to-end in a walkthrough; full exercise/practice/
interview/project depth at the standard count; real, run-verified code;
and honest, in-text disclosure of both its live-model-testing
limitation and (found and fixed during this very audit) a citation that
had gone stale since it was first drafted. The one real, caught issue
(expired-certificate citation) is exactly the kind of problem this
audit process exists to catch — logged here in full rather than
quietly fixed and left unmentioned.
