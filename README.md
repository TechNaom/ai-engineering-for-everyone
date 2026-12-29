<a href="https://github.com/TechNaom"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/TechNaom/TechNaom/main/assets/brand/logo-dark.svg">
  <img src="https://raw.githubusercontent.com/TechNaom/TechNaom/main/assets/brand/logo-light.svg" alt="TechNaom AI R&amp;D Lab" height="44">
</picture></a>

# AI Engineering for Everyone

Free, interactive course on the production engineering discipline
around building and operating LLM-powered systems: the LLM engineering
stack, system design (including when to reach for RAG, fine-tuning, or
an agent instead of a plain prompt), prompt engineering as a versioned
software artifact, evaluation-driven development, cost/latency/
reliability engineering, deployment patterns, and observability —
closing with a capstone that architects a complete production LLM
system.

<img src="https://raw.githubusercontent.com/TechNaom/TechNaom/main/assets/icons/link.svg" width="16" height="16" align="center" alt=""> **Repo:** <https://github.com/TechNaom/ai-engineering-for-everyone>
<img src="https://raw.githubusercontent.com/TechNaom/TechNaom/main/assets/icons/link.svg" width="16" height="16" align="center" alt=""> **Live UI:** <https://technaom.github.io/ai-engineering-for-everyone/>

This course follows the same philosophy as the rest of the TechNaom
"for Everyone" ecosystem:

- Plain-language first, without hiding the real engineering.
- One chapter at a time, validated before scaling.
- No signup required to *read or run* the course. Hands-on chapters
  that need a real model run against a local, open-source model via
  [Ollama](https://ollama.com) by default — no API key, no account, no
  per-run cost — with a documented option to point the same code at a
  hosted provider instead, useful here specifically for real
  production cost/latency numbers a local model can't represent.
- Browser-first learning pages.
- Every practice is tied to a real production failure mode it
  prevents, never taught as abstract "best practice."
- Hands-on code tested for real before being written into a lesson.
- Interview-ready explanations.
- Strong architecture and trade-off thinking.

All examples, scenarios, exercises, projects, and thought-process
journals in this course are original.

## What this is

`AI Engineering for Everyone` sits above and between the rest of the
TechNaom ecosystem: `genai-for-everyone` teaches LLM literacy,
`rag-for-everyone` and `mcp-for-everyone` teach architecture-specific
depth, `ai-coding-agents-for-everyone` teaches one application
category, and `ai-security-for-everyone` teaches security assuming the
system already works. This course teaches the discipline that turns a
working demo into a system you can actually ship, operate, debug, and
afford — architecture-agnostic, applying whether the underlying
feature is a plain prompt, a RAG pipeline, or an agent. Full reasoning
and a grep-verified cross-course overlap check live in
[`docs/discovery-notes.md`](docs/discovery-notes.md).

## Model/API versions

Hands-on chapters that need a real model use the plain **`openai`**
Python package (`pip install openai`) pointed, by default, at
**Ollama**'s local OpenAI-compatible endpoint — zero cost, zero API
key. A documented option points the exact same code at a hosted
provider (OpenAI, Anthropic, Gemini — all expose OpenAI-compatible
endpoints), relevant here specifically because this course's cost and
latency chapters need numbers closer to real production behavior than
a local model provides. See `docs/course-architecture.md` for the full
policy, including this session's live Ollama reachability check.

## Who this is for

- **Backend/software engineers** moving into AI-powered features.
- **Data scientists / ML engineers** who need production engineering
  skills beyond a notebook.
- **`genai-for-everyone` graduates** who can build a demo and want the
  next step.
- **Engineering leads** standardizing how their team ships LLM
  features.

## How to use this course

**Just want to learn?** Nothing to install, no sign-up.

1. Open the [course website](https://technaom.github.io/ai-engineering-for-everyone/) and click **Start Chapter 1**.
2. In each chapter, read the lesson, take the quiz, then do the exercise, the practice and, where there is one, the project.
3. Finish with the interview questions, and say your answers out loud.
4. See all 13 chapters in the [roadmap](https://technaom.github.io/ai-engineering-for-everyone/docs/curriculum/index.html).

**Want to run the code too?**

1. Install [Python](https://www.python.org/downloads/) 3.10 or newer. On Windows, tick **Add Python to PATH**.
2. On this page, click **Code**, then **Download ZIP**, and extract it.
3. Open a terminal in the extracted folder and run:

```bash
cd chapters/chapter-01-the-llm-engineering-stack/exercises
python solution.py
```

On Mac or Linux, type `python3` in place of `python`. Every chapter works the same way: write your answer in `starter.py`, then compare it with `solution.py`.
The exercise solutions run with plain Python, so there is nothing more to install.

## Learning path

See [`docs/curriculum/CURRICULUM_MAP.md`](docs/curriculum/CURRICULUM_MAP.md)
for the full module/chapter roadmap, learning outcomes, and project
ladder.

## Repository structure

```text
ai-engineering-for-everyone/
  chapters/            per-chapter lessons, quizzes, labs, interview prep
  docs/curriculum/      curriculum map (source of truth) + styled roadmap
  docs/discovery-notes.md   positioning/scope decisions and reasoning
  docs/course-architecture.md
  templates/            reusable chapter/quiz/lab/project templates
  assessments/          quizzes, written exams, interview questions
  quality-audits/       per-chapter quality gate checklists
  assets/                shared site styling, sidebar, progress, quiz engine
  PROJECT_STATE.md       current build status (read this first)
  AI_HANDOFF.md          for any AI coding assistant picking this up cold
```

## Current status

**All 13 of 13 chapters are live — the course is complete.** Module 1
(The Engineering Mental Model), Module 2 (Prompt Engineering as a
Software Discipline, including its combined written exam), Module 3
(Evaluation-Driven Development), Module 4 (Production Engineering: Cost,
Latency, Reliability), Module 5 (Shipping and Operating LLM Systems —
Chapter 11 "Deployment Patterns for LLM Applications" and Chapter 12
"Observability for LLM Systems", including Module 5's own combined
deployment-plan-plus-observability-review assessment), and Module 6
(Capstone — Chapter 13 "Capstone: Architecting and Shipping a Production
LLM System", a Level 4 architecture challenge composing every prior
chapter's own method into one business problem) are all fully built.
Chapter 1 is the reference chapter the rest of the course's structure and
depth is built to match. A whole-repo validation pass confirmed all four
registration surfaces, `scripts/local_check.sh`, and every chapter
cross-link are consistent with a complete, 13-of-13 course. See
`PROJECT_STATE.md` for the full, current status.

## Projects

Four project levels, from guided to architecture-challenge — see the
curriculum map's Projects section.

## Capstone

Architect and defend a complete production LLM system for a realistic
business problem — a full architecture, evaluation plan,
cost/latency/reliability budget, deployment plan, and observability
plan — matching the same rigor as `ai-security-for-everyone`'s
security-architecture capstone.

## Contributing

Solo-maintained; not open to external PRs. See `CONTRIBUTING.md` if
you're forking this for your own use.

## License

Code is licensed under [MIT](LICENSE). Educational content (lessons,
diagrams, exercises, interview questions) is licensed under
[CC BY 4.0](LICENSE-CONTENT).

## Follow me

- Website: https://manoharpapasani.pages.dev
- LinkedIn: https://www.linkedin.com/in/manohar-papasani-b89916aa/
- GitHub: https://github.com/TechNaom
