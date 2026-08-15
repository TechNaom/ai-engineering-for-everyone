# AI Engineering for Everyone — Curriculum Map

LAST_REVIEWED: 2026-08-15

## Course Size

Focused emerging topic: 13 chapters, 4 projects (L1–L4), 1 capstone —
same sizing model as `mcp-for-everyone`, `ai-coding-agents-for-everyone`,
and `ai-security-for-everyone`.

## Course Vision

Full reasoning and cross-course overlap check in `../discovery-notes.md`.
In short: this course teaches the **production engineering discipline**
around building and operating LLM-powered systems — prompt engineering
as a software practice, evaluation-driven development, cost/latency/
reliability engineering, deployment, and observability, plus the
engineering judgment of when to reach for a plain prompt, RAG,
fine-tuning, or an agent. It is architecture-agnostic and sits above and
between `genai-for-everyone` (literacy), `rag-for-everyone` and
`mcp-for-everyone` (architecture-specific depth),
`ai-coding-agents-for-everyone` (one application category), and
`ai-security-for-everyone` (security, assumes the system already works).

## Personas

- **Backend/software engineer moving into AI-powered features** — has
  production software discipline, new to applying it to a
  nondeterministic model call.
- **Data scientist moving into production engineering** — comfortable
  with model behavior, new to keeping a model-backed feature reliable,
  fast, and affordable at real traffic.
- **`genai-for-everyone` graduate wanting the next step** — has
  literacy and basic prompting, has only shipped a demo.
- **Engineering lead standardizing team practice** — needs a repeatable
  process to hand to a team, not just personal skill.

## Prerequisites

- Comfortable with Python (`python-for-everyone` level).
- Soft prerequisite: `genai-for-everyone` for baseline LLM literacy and
  basic prompting — this course goes deep exactly where that course
  stops (shipping and operating, not just prompting).

## Learning Outcomes

1. Explain the LLM engineering stack (interface/prompt, evaluation,
   cost/latency, reliability, deployment, observability layers) and use
   it to diagnose a real feature's gaps.
2. Design an LLM-powered feature's architecture, including a reasoned
   prompt-vs-RAG-vs-fine-tune-vs-agent decision.
3. Treat a prompt as a versioned, tested software artifact.
4. Build an evaluation harness (golden sets, metrics, LLM-as-judge,
   human-in-the-loop) that catches regressions before users do.
5. Engineer cost, latency, and reliability into a production LLM
   pipeline with real budgets and controls.
6. Deploy and version an LLM-powered feature with a real rollout
   strategy.
7. Instrument an LLM system for observability that predicts, not just
   records, incidents.
8. Architect and defend a complete production LLM system end to end
   (the capstone).

## Module Architecture

### Module 1 — The Engineering Mental Model
**Purpose:** the stack-level mental model and the architecture decision
that everything else in the course deepens one piece of.
**Outcomes:** name and diagnose gaps against the six-layer LLM
engineering stack; design a feature's architecture including a reasoned
prompt/RAG/fine-tune/agent trade-off.
**Chapters:** 1, 2
**Labs:** diagnose a given LLM feature's stack gaps; design an
architecture for a new one
**Assessment:** concept + architecture-design exercise

### Module 2 — Prompt Engineering as a Software Discipline
**Purpose:** turn "writing a good prompt" into a real software practice.
**Prerequisites:** Module 1
**Outcomes:** version and test a prompt like code; design a structured-
output/tool-calling contract a downstream system can rely on.
**Chapters:** 3, 4
**Labs:** template and version-control a production prompt; define and
validate a structured-output contract
**Assessment:** prompt-versioning + contract-design exam

### Module 3 — Evaluation-Driven Development
**Purpose:** catch regressions before users do — the discipline most
LLM tutorials skip entirely.
**Prerequisites:** Module 2
**Outcomes:** build a golden-set evaluation harness; use LLM-as-judge
and human-in-the-loop review appropriately; wire evaluation into a
regression-testing (CI-for-prompts) process.
**Chapters:** 5, 6, 7
**Labs:** build a real evaluation harness against a golden set; catch a
planted regression with it
**Assessment:** build-and-run an evaluation harness against a provided
pipeline

### Module 4 — Production Engineering: Cost, Latency, Reliability
**Purpose:** the non-functional engineering that separates a demo from
a production system.
**Prerequisites:** Module 3
**Outcomes:** control cost via tokens/caching/routing; control latency
via streaming/batching/parallelism; control reliability via retries/
fallbacks/circuit breakers.
**Chapters:** 8, 9, 10
**Labs:** cost-optimize a given pipeline against a budget; add
reliability controls to a pipeline with a simulated flaky dependency
**Assessment:** applied cost/latency/reliability engineering exercise

### Module 5 — Shipping and Operating LLM Systems
**Purpose:** get a feature into production and keep it observable once
it's there.
**Prerequisites:** Module 4
**Outcomes:** choose and implement a deployment/rollout pattern for an
LLM feature; instrument a pipeline for real observability.
**Chapters:** 11, 12
**Labs:** design a rollout plan with rollback; instrument a given
pipeline with structured logging, tracing, and the right monitors
**Assessment:** deployment-plan + observability-instrumentation review

### Module 6 — Capstone
**Purpose:** architect-level synthesis.
**Prerequisites:** Module 5
**Outcomes:** design and defend a complete production LLM system, with
real architecture, evaluation, cost/latency/reliability, deployment,
and observability plans.
**Chapters:** 13
**Assessment:** capstone rubric (architecture challenge, Level 4)

## Chapter Roadmap

| # | Chapter | Module | Difficulty |
|---|---------|--------|------------|
| 1 | The LLM Engineering Stack | 1 | Beginner |
| 2 | System Design for LLM-Powered Features | 1 | Intermediate |
| 3 | Prompt Engineering as Software | 2 | Intermediate |
| 4 | Structured Output and Tool-Calling Contracts | 2 | Intermediate |
| 5 | Building an Evaluation Harness | 3 | Advanced |
| 6 | LLM-as-Judge and Human-in-the-Loop Evaluation | 3 | Advanced |
| 7 | Regression Testing LLM Pipelines | 3 | Advanced |
| 8 | Cost Engineering: Tokens, Caching, and Model Routing | 4 | Advanced |
| 9 | Latency Engineering: Streaming, Batching, and Parallelism | 4 | Advanced |
| 10 | Reliability Engineering: Retries, Fallbacks, and Circuit Breakers | 4 | Advanced |
| 11 | Deployment Patterns for LLM Applications | 5 | Advanced |
| 12 | Observability for LLM Systems | 5 | Advanced |
| 13 | Capstone: Architecting and Shipping a Production LLM System | 6 | Architect |

## Projects

- **L1 Guided** — Diagnose a given LLM feature's stack gaps and design
  a fix plan (ships after Ch. 2).
- **L2 Assisted** — Build and run an evaluation harness against a
  provided pipeline, partial scaffold (ships after Ch. 7).
- **L3 Independent** — Add cost/latency/reliability controls and a
  deployment + observability plan to a provided production pipeline, no
  scaffold (ships after Ch. 12).
- **L4 Architecture Challenge** — Design and defend a complete
  production LLM system for a realistic business problem; business
  problem only (this is the capstone, Ch. 13).

## Cross-Course Links

- Builds on: `python-for-everyone` (baseline), `genai-for-everyone`
  (LLM literacy and prompting basics)
- Builds on but does not duplicate: `rag-for-everyone` (RAG
  architecture depth), `mcp-for-everyone` and
  `ai-coding-agents-for-everyone` (tool-calling/agent architecture
  depth)
- Assumes but does not re-teach: `ai-security-for-everyone` (threat
  modeling, injection defense, red-teaming)
- Feeds: future `Context Engineering for Everyone`, `LLM Evaluation for
  Everyone`, an expanded `Agentic AI for Everyone`, `Observability for
  Everyone`, `AI Governance for Everyone`, `Multimodal AI for
  Everyone`, `AI Deployment for Everyone`, and `AI Architecture for
  Everyone` — this course is the shared engineering foundation those
  build on.
