# AI Engineering for Everyone — Course Architecture

## Reference Pattern

Structural reference: `TechNaom/ai-security-for-everyone` (the most
recently completed, most refined pattern in the ecosystem as of this
course's build). Reuse:

- Root `index.html` GitHub Pages entry point + `docs/curriculum/index.html`
  styled roadmap.
- Shared `assets/` (style.css, sidebar.js, progress.js, quiz-engine.js,
  home.js, chapters-data.js) — copied and rebranded
  (`AIEFE_MODULES`, `AIEFEProgress`, `aiefe-progress`), structure only.
- `chapters/chapter-XX-slug/` per-chapter folders using the rich
  per-chapter file pattern (per
  [[feedback-course-structural-reference]], the ecosystem's
  going-forward default): `lesson.html`, `quiz.html`,
  `interview-questions.html` + `.md`,
  `exercises/{index.html,starter.py,solution.py,README.md}`,
  `practice/{index.html,starter.py,solution.py,README.md}`,
  `project/{index.html,starter.py,solution.py,README.md}` (+
  `RUBRIC.md` where a chapter ships a real, non-preview project).
- `templates/`, `assessments/` (including
  `templates/written-exam.template.html` rendered as styled HTML),
  `quality-audits/`.
- `PROJECT_STATE.md`, `AI_HANDOFF.md` from day one.
- **CI**: `.github/workflows/ci.yml` and `scripts/local_check.sh`
  copied from `ai-security-for-everyone` and adapted — includes the
  `# CI: LONG_RUNNING_SERVER` / `# CI: NEEDS_LIVE_SERVER=` marker
  convention, `practice/solution.py` coverage, and `.gitkeep` in every
  empty directory from the start (avoiding the bootstrap bug found and
  fixed in two prior sibling courses).

Do not reuse any sibling course's lesson content, examples, or project
stories. All examples, attack-adjacent or defense-adjacent framing
(where relevant to security cross-links), and interview answers are
original to this course.

## Production Depth Standard

Same bar as the rest of the ecosystem: 8 exercises per chapter (5+
production-gear), 8 practice scenarios, 8 interview questions across
all 4 levels, a tested project. Every code example is run before being
written into a lesson.

## Model/API Policy

Inherits `ai-coding-agents-for-everyone`'s and
`ai-security-for-everyone`'s resolved policy directly, not
re-litigated: **fully local, open-source by default** via the plain
`openai` Python package pointed at **Ollama**'s local
OpenAI-compatible endpoint (`base_url="http://localhost:11434/v1"`),
zero API key, zero cost. A documented, one-parameter "use a hosted
provider instead" option (OpenAI, Anthropic, Gemini all expose
OpenAI-compatible endpoints) is included for learners who want
production-grade latency/cost numbers closer to what they'll see in a
real deployment — this course's cost/latency chapters (8-9) explicitly
note that Ollama's local numbers are not representative of hosted
production latency/cost, and teach the budgeting *method*, not a
specific provider's price list, for exactly that reason.

Ollama status is checked fresh at the start of any chapter whose
examples depend on a live model call, and any live-testing limitation
is honestly disclosed in the lesson text itself, not just the quality
audit — same discipline as every sibling course.

## Engineering-Specific Framing (non-negotiable)

This course teaches *production engineering discipline*, not a bigger
prompting tutorial. Every chapter must connect its topic back to a
real production failure mode (a regression that shipped, a cost spike,
a latency cliff, an outage, a debugging session with no visibility) —
never present a technique as "best practice" without the concrete
failure it prevents. Every hands-on artifact (an eval harness, a cost
tracker, a retry wrapper, a logging shim) must be real, runnable code,
not pseudocode — matching the ecosystem's "tested code before writing"
rule.

## Conversational Clarity Standard

Same as the rest of the ecosystem: explain like a helpful senior
engineer beside the learner, story-first, real trade-offs unpacked
patiently — including for architecture decisions, where "why this and
not that" matters more than a list of options.

## Builder Thought-Process Layer

Every chapter includes a visible reasoning section (problem framing,
options considered, chosen approach, validation, observed failure,
decision) — same pattern as the rest of the ecosystem, adapted to
engineering decisions (what's the actual failure mode, what does this
practice really prevent vs. what it doesn't, what's the residual risk/
cost after the fix).
