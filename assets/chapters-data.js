/*
  Single source of truth for the AI Engineering for Everyone chapter
  roster. Mirrors the ai-security-for-everyone pattern: sidebar.js and
  home.js render navigation from this file. A chapter is "live" iff it
  has a `path` -- omit `path` for chapters that don't exist yet, do not
  set a placeholder path, or sidebar/home will link to a 404. The same
  rule applies to a module's `examPath`: set it to null until that
  module's written exam actually exists in assessments/written-exams/.
  Chapters 1-2 (Module 1, complete), Chapters 3-4 (Module 2, complete,
  including its combined written exam), Chapters 5-7 (Module 3, complete),
  Chapters 8-10 (Module 4, complete), and Chapters 11-12 (Module 5,
  complete) are live as of this build -- see PROJECT_STATE.md for status.
  Chapter 5's `path` was found missing (registered nowhere in this file)
  during Chapter 6's build session and added here as a disclosed fix, not
  a content change to Chapter 5 itself.
*/

window.AIEFE_MODULES = [
  {
    title: "Module 1 — The Engineering Mental Model",
    summary: "The six-layer LLM engineering stack, and how to design an LLM feature's architecture.",
    examPath: null,
    chapters: [
      {
        id: "chapter-01",
        num: 1,
        title: "The LLM Engineering Stack",
        description: "Why a good prompt isn't a production system, and the six-layer stack that closes the gap.",
        path: "chapters/chapter-01-the-llm-engineering-stack/lesson.html"
      },
      {
        id: "chapter-02",
        num: 2,
        title: "System Design for LLM-Powered Features",
        description: "Designing an LLM feature's architecture, including the prompt/RAG/fine-tune/agent decision.",
        path: "chapters/chapter-02-system-design-for-llm-powered-features/lesson.html"
      }
    ]
  },
  {
    title: "Module 2 — Prompt Engineering as a Software Discipline",
    summary: "Turning a good prompt into a versioned, tested software artifact.",
    examPath: "assessments/written-exams/module-2-prompt-versioning-and-contract-design-exam.html",
    chapters: [
      {
        id: "chapter-03",
        num: 3,
        title: "Prompt Engineering as Software",
        description: "Templates, versioning, and review for prompts, the way you'd treat any other code.",
        path: "chapters/chapter-03-prompt-engineering-as-software/lesson.html"
      },
      {
        id: "chapter-04",
        num: 4,
        title: "Structured Output and Tool-Calling Contracts",
        description: "Designing an output contract a downstream system can actually rely on.",
        path: "chapters/chapter-04-structured-output-and-tool-calling-contracts/lesson.html"
      }
    ]
  },
  {
    title: "Module 3 — Evaluation-Driven Development",
    summary: "Catching a regression before your users do.",
    examPath: null,
    chapters: [
      {
        id: "chapter-05",
        num: 5,
        title: "Building an Evaluation Harness",
        description: "Golden sets, metrics, and a real harness you can run against any pipeline.",
        path: "chapters/chapter-05-building-an-evaluation-harness/lesson.html"
      },
      {
        id: "chapter-06",
        num: 6,
        title: "LLM-as-Judge and Human-in-the-Loop Evaluation",
        description: "When an LLM judge is trustworthy, and when a human has to be in the loop.",
        path: "chapters/chapter-06-llm-as-judge-and-human-in-the-loop-evaluation/lesson.html"
      },
      {
        id: "chapter-07",
        num: 7,
        title: "Regression Testing LLM Pipelines",
        description: "CI for prompts: catching a silent behavior regression before it ships.",
        path: "chapters/chapter-07-regression-testing-llm-pipelines/lesson.html"
      }
    ]
  },
  {
    title: "Module 4 — Production Engineering: Cost, Latency, Reliability",
    summary: "The non-functional engineering that separates a demo from a production system.",
    examPath: null,
    chapters: [
      {
        id: "chapter-08",
        num: 8,
        title: "Cost Engineering: Tokens, Caching, and Model Routing",
        description: "Real budgets, real controls -- not hoping the bill stays reasonable.",
        path: "chapters/chapter-08-cost-engineering-tokens-caching-and-model-routing/lesson.html"
      },
      {
        id: "chapter-09",
        num: 9,
        title: "Latency Engineering: Streaming, Batching, and Parallelism",
        description: "Making an LLM feature feel fast, and knowing what actually moves the needle.",
        path: "chapters/chapter-09-latency-engineering-streaming-batching-and-parallelism/lesson.html"
      },
      {
        id: "chapter-10",
        num: 10,
        title: "Reliability Engineering: Retries, Fallbacks, and Circuit Breakers",
        description: "Keeping a feature up when the model provider isn't.",
        path: "chapters/chapter-10-reliability-engineering-retries-fallbacks-and-circuit-breakers/lesson.html"
      }
    ]
  },
  {
    title: "Module 5 — Shipping and Operating LLM Systems",
    summary: "Getting a feature into production, and staying able to debug it once it's there.",
    examPath: null,
    chapters: [
      {
        id: "chapter-11",
        num: 11,
        title: "Deployment Patterns for LLM Applications",
        description: "Shadow, canary, rollback, and config-vs-code separation for model-backed features.",
        path: "chapters/chapter-11-deployment-patterns-for-llm-applications/lesson.html"
      },
      {
        id: "chapter-12",
        num: 12,
        title: "Observability for LLM Systems",
        description: "Logging, tracing, and monitoring that predicts an incident, not just records one.",
        path: "chapters/chapter-12-observability-for-llm-systems/lesson.html"
      }
    ]
  },
  {
    title: "Module 6 — Capstone",
    summary: "Architect-level synthesis.",
    examPath: null,
    chapters: [
      {
        id: "chapter-13",
        num: 13,
        title: "Capstone: Architecting and Shipping a Production LLM System",
        description: "A Level 4 architecture challenge closing the course.",
        path: "chapters/chapter-13-capstone-architecting-and-shipping-a-production-llm-system/lesson.html"
      }
    ]
  }
];
