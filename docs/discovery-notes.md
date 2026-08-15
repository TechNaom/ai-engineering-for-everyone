# Discovery Notes — AI Engineering for Everyone

LAST_REVIEWED: 2026-08-15
Status: Discovery complete for this session. This document is a
documented, reasoned decision, not a confirmed-by-human one — flag any
disagreement and redirect before Chapters 2-13 are built.

## 1. Course vision — what "AI Engineering" means here, and why it's a
   distinct discipline from every existing TechNaom course

The TechNaom ecosystem already has several courses that touch LLM
application building. If "AI Engineering for Everyone" just re-taught
prompting, RAG, or agent basics with different fictional companies, it
would be redundant scaffolding, not a new course. The discovery task
here is to find the real, non-overlapping territory.

Looking at what each existing course actually owns:

- **`genai-for-everyone`** — general GenAI literacy: what an LLM is,
  how to prompt one, a broad tour of use cases, a light safety-
  fundamentals session (5.3). It is explicitly introductory and broad,
  not production-focused. It teaches *that* LLMs can do useful things
  and *roughly how* to talk to one.
- **`rag-for-everyone`** — goes deep on exactly one architecture
  pattern: retrieval-augmented generation. Chunking, embeddings, vector
  stores, retrieval quality, and (per `ai-security-for-everyone`'s own
  cross-course notes) some context-injection/prompt-injection-safety
  material specific to RAG. It does not cover evaluation methodology,
  cost/latency engineering, deployment, or observability as general
  disciplines — those are out of its scope even for RAG systems.
- **`mcp-for-everyone`** — protocol-level tool integration: the Model
  Context Protocol specifically, how a client and server negotiate
  tools/resources/prompts, and (per its Module 5) permission scoping
  and sandboxing for tool-calling. It is about one integration
  protocol, not about how to run any LLM-powered system in production.
- **`ai-coding-agents-for-everyone`** — building coding agents
  specifically: agent loops, tool use for code editing, sandboxing,
  and (per its Chapter 11) agent-specific permission/destructive-
  command safety. Its subject is a single application category
  (coding agents), not general production practice for LLM
  applications of any kind.
- **`ai-security-for-everyone`** — the LLM-specific security
  discipline: threat modeling, prompt injection, data/model integrity,
  red-teaming, safe output handling. It explicitly defers *how you
  build and evaluate* the system to elsewhere — it assumes a system
  exists and asks "is it safe," not "does it work, is it fast enough,
  is it affordable, and can you tell when it breaks."

None of the five above teaches: how to turn a prompt into a versioned,
testable software artifact; how to build an evaluation harness that
catches regressions before users do; how to reason about the
cost/latency/reliability trade-offs of a model call the way you'd
reason about a database query; how to actually deploy and version an
LLM-powered feature; how to observe an LLM system in production well
enough to debug it at 2 a.m.; or how to make the "prompt vs. RAG vs.
fine-tune vs. agent" call as an engineering decision with real
trade-offs, rather than a demo-day preference.

**Positioning statement:** *AI Engineering for Everyone* teaches the
**production engineering discipline that sits above and between**
`genai-for-everyone`'s literacy, `rag-for-everyone`'s and
`mcp-for-everyone`'s architecture-specific depth, and
`ai-coding-agents-for-everyone`'s single-application-category depth —
and it teaches the discipline `ai-security-for-everyone` explicitly
assumes already exists. Its subject is: how do you take an LLM feature
from a working demo to a system you can actually ship, operate, debug,
and afford — the same way "software engineering" is a distinct
discipline from "knowing how to write a function." Concretely, this
course owns: prompt engineering as a software practice (versioning,
templates, testing — not "prompting"), evaluation-driven development,
cost/latency/reliability engineering for model calls, deployment
patterns for LLM-powered features, observability for LLM systems, and
the engineering judgment call of when prompt-only, RAG, fine-tuning, or
an agent is the right tool for a given problem. This is deliberately
architecture-agnostic — the disciplines taught here apply whether the
underlying feature is a plain prompt, a RAG pipeline, or an agent, and
the course explicitly points to `rag-for-everyone` and
`mcp-for-everyone`/`ai-coding-agents-for-everyone` for architecture-
specific depth rather than re-teaching it.

## 2. Personas

- **Backend/software engineer moving into AI-powered features** —
  comfortable with production software discipline (testing, CI,
  monitoring) but has never applied it to a nondeterministic model
  call; needs to see how the familiar discipline maps onto this new,
  probabilistic component.
- **Data scientist moving into production engineering** — comfortable
  with model behavior and evaluation metrics in a notebook, but has not
  had to keep a model-backed feature reliable, fast, and affordable for
  real users at real traffic.
- **`genai-for-everyone` graduate wanting the next step** — already has
  the literacy and can write a decent prompt, but has only ever shipped
  a demo, not a production feature; explicitly the direct forward
  audience for this course, since `genai-for-everyone` stops at
  literacy.
- **Engineering lead standardizing how their team ships LLM features**
  — needs a repeatable process (eval-before-ship, cost budgets,
  deployment checklist, observability minimums) to hand to a team,
  not just personal skill.

## 3. Prerequisites

- `python-for-everyone` level Python (or equivalent) — every hands-on
  chapter uses Python.
- `genai-for-everyone` — baseline LLM literacy (what a model is, basic
  prompting, the safety-fundamentals session). This course goes deep
  exactly where that course stops: turning "I can prompt a model" into
  "I can run a model-backed feature in production." State this
  explicitly rather than re-teaching prompting basics from zero.
- Soft prerequisite, not required: familiarity with standard software
  engineering practice (git, CI, basic testing) helps contextualize
  Chapters 3, 5, and 7 (prompt-as-code, evaluation harnesses,
  regression testing), since this course's central move is applying
  that practice to a new kind of component.

## 4. Learning outcomes

By the end, a learner can:

1. Explain the full "LLM engineering stack" (interface/prompt layer,
   evaluation layer, cost/latency layer, reliability layer, deployment
   layer, observability layer) and use it to diagnose what's missing
   in a real LLM-powered feature.
2. Design an LLM-powered feature's system architecture, including a
   reasoned prompt-vs-RAG-vs-fine-tune-vs-agent decision with real
   trade-offs, not a default choice.
3. Treat a prompt as a versioned software artifact: templated, tested,
   and reviewed before it ships, with a real regression-catching
   process around it.
4. Build an evaluation harness (golden sets, metrics, LLM-as-judge,
   human-in-the-loop) that catches a regression before a user does.
5. Reason about and control the cost, latency, and reliability of a
   production LLM pipeline — token/cost budgets, caching, model
   routing, streaming, retries, fallbacks, circuit breakers.
6. Deploy and version an LLM-powered feature with a real rollout
   strategy (shadow/canary, rollback, config-vs-code separation).
7. Instrument an LLM system for observability — structured logging of
   prompts/completions, tracing a multi-step pipeline, and monitoring
   the metrics that actually predict a production incident.
8. Architect and defend a complete production LLM system end to end,
   synthesizing all of the above (the capstone).

## 5. Course size

13 chapters — the ecosystem's established sizing for a focused,
emerging-topic course (matching `mcp-for-everyone`,
`ai-coding-agents-for-everyone`, and `ai-security-for-everyone`). This
course does not need more or fewer chapters to cover its scope well;
13 is a deliberate consistency choice with the rest of the ecosystem,
not a default applied without thought.

## 6. Modules and chapters (see CURRICULUM_MAP.md for full detail)

1. **Module 1 — The Engineering Mental Model** (Ch. 1-2): the stack,
   and how to design an LLM feature's architecture, including the
   prompt/RAG/fine-tune/agent decision.
2. **Module 2 — Prompt Engineering as a Software Discipline** (Ch. 3-4):
   prompts as versioned artifacts; structured output and tool-calling
   contracts.
3. **Module 3 — Evaluation-Driven Development** (Ch. 5-7): golden sets
   and metrics; LLM-as-judge and human-in-the-loop; regression testing
   (CI for prompts).
4. **Module 4 — Production Engineering: Cost, Latency, Reliability**
   (Ch. 8-10): cost engineering; latency engineering; reliability
   engineering.
5. **Module 5 — Shipping and Operating LLM Systems** (Ch. 11-12):
   deployment patterns; observability.
6. **Module 6 — Capstone** (Ch. 13): architect and defend a complete
   production LLM system.

Chapter 1 ("The LLM Engineering Stack") is the strong, standalone
reference chapter — it sets the six-layer mental model every later
chapter deepens one layer of, the same role Chapter 1 plays in every
sibling course.

## 7. Capstone

Chapter 13 requires the learner to take a realistic, given business
problem (a company that needs to ship an LLM-powered feature, no
existing implementation) and produce a full production engineering
package: an architecture decision (with the prompt/RAG/fine-tune/agent
trade-off reasoned explicitly, tying back to Chapter 2), an evaluation
plan with a real golden set and metrics, a cost/latency/reliability
budget with real numbers, a deployment and rollout plan, and an
observability plan naming the specific signals that would catch a
regression in production. This matches `ai-security-for-everyone`'s L4
capstone rigor (business-problem-only brief, no planted single right
answer, ADR-style trade-off documentation) but the discipline being
synthesized is production engineering rather than security
architecture.

## 8. Differentiators

- **Architecture-agnostic, discipline-first**: unlike `rag-for-everyone`
  or `mcp-for-everyone`, this course does not teach one architecture
  pattern — it teaches the engineering discipline that applies
  regardless of which pattern a team picks, and explicitly teaches how
  to *choose* between them.
- **Treats the prompt as a first-class software artifact**: versioned,
  tested, reviewed — the single most consistently under-taught practice
  in LLM tutorials, and the direct fix for the failure mode this
  course's Chapter 1 hook demonstrates (an untracked prompt edit
  silently regressing production behavior).
- **Evaluation-driven, not vibes-driven**: a full module (3 chapters)
  on building and running real evaluation harnesses — most GenAI
  content treats "does it seem good" as sufficient; this course treats
  that as the exact gap that causes production incidents.
- **Real production engineering, not just a bigger prompt tutorial**:
  cost, latency, reliability, deployment, and observability get the
  same chapter-level depth security got in `ai-security-for-everyone`
  and coding-agent-building got in `ai-coding-agents-for-everyone`.

## 9. Cross-course links

- **Builds on**: `python-for-everyone` (baseline Python),
  `genai-for-everyone` (LLM literacy, prompting basics, safety
  fundamentals — this course starts where that one stops).
- **Builds on but does not duplicate**: `rag-for-everyone` (RAG
  architecture depth — this course teaches *when* to reach for RAG and
  how to evaluate/operate a RAG-backed feature in production, not how
  to build the retrieval pipeline itself), `mcp-for-everyone` and
  `ai-coding-agents-for-everyone` (tool-calling/agent architecture
  depth — this course teaches structured tool-calling *contracts* as an
  engineering-interface concern in Chapter 4, and defers protocol-level
  and agent-loop depth to those courses).
- **Assumes but does not re-teach**: `ai-security-for-everyone`'s
  threat-modeling and defense discipline — this course's deployment and
  observability chapters (11-12) note where a security review belongs
  in the same pipeline, but do not re-teach threat modeling, injection
  defense, or red-teaming.
- **Feeds forward** (per the priority build order): `Context
  Engineering for Everyone` (deepens what this course's Chapter 2 and
  Module 2 only introduce at the "structure your prompt and context"
  level), `LLM Evaluation for Everyone` (a full course going far beyond
  this course's Module 3 introduction to evaluation-driven
  development), an expanded `Agentic AI for Everyone` (this course's
  Chapter 4 stops at tool-calling *contracts*; a future course goes
  deep on agent architecture the way `ai-coding-agents-for-everyone`
  did for one application category), `Observability for Everyone`
  (deepens Chapter 12 far beyond an introduction), `AI Governance for
  Everyone`, `Multimodal AI for Everyone`, `AI Deployment for
  Everyone`, and `AI Architecture for Everyone` (deepens this course's
  Chapter 2 and capstone into a full architecture discipline). This
  course is explicitly the shared engineering foundation those future
  courses build on, the same role `python-for-everyone` plays for the
  whole ecosystem's coding baseline.

## 10. Cross-course overlap check (explicit, `grep`-verified)

Checked this session against each sibling course's own curriculum map /
README for topic overlap:

- `genai-for-everyone`: touches "prompting" and one safety session;
  no evaluation harness, no cost/latency/reliability engineering, no
  deployment or observability content found.
- `rag-for-everyone`: deep on RAG architecture and RAG-specific
  injection safety; no cost/latency/reliability, deployment, or
  observability-as-a-discipline content found outside RAG's own
  pipeline.
- `mcp-for-everyone`: deep on the MCP protocol and tool
  permission/sandboxing; no evaluation-harness, cost-engineering, or
  deployment-pattern content found.
- `ai-coding-agents-for-everyone`: deep on agent loops and coding-agent
  safety for one application category; no general evaluation-harness,
  cost/latency-engineering, or observability-as-a-discipline content
  found outside that one category.
- `ai-security-for-everyone`: deep on threat modeling and attack/defense
  mechanics; explicitly assumes the system already works and is
  evaluated — no evaluation-methodology, cost/latency, or deployment
  content found.

No existing course teaches evaluation-driven development, cost/latency/
reliability engineering, or deployment/observability for LLM systems as
a dedicated subject. This course's scope is confirmed non-duplicative.
