# Chapter 7 Quality Audit: Regression Testing LLM Pipelines

Self-critique written the same session this chapter was built, following
the same honest-audit format as `quality-audits/chapter-01-audit.md`
through `quality-audits/chapter-06-audit.md`. This chapter completes
Module 3 (Evaluation-Driven Development).

## What this chapter actually teaches, and what it deliberately doesn't

Chapter 5 built the harness (golden sets, deterministic scoring,
smoke-vs-real-eval, a swappable model interface, persisted run history).
Chapter 6 built a calibrated LLM-as-judge for the fields deterministic
scoring can't reach, plus a human-in-the-loop sampling and escalation
policy. This chapter does not rebuild or re-derive either — it assumes
both exist and are working, and spends its own depth on wiring them
into a merge-blocking regression gate: the precise definition of a
regression (a drop against the last known-good baseline, not any score
below a fixed floor), per-field threshold design instead of one global
threshold, treating a judge score's uncertainty differently from a
deterministic check's certainty in the gate's own decision logic, and
routing genuinely uncertain judge-field regressions to Chapter 6's
human-review policy rather than the gate silently guessing either
direction. This closes Module 3's stated purpose ("catch regressions
before users do") by making the module's measurement mechanisms
enforced rather than optional.

## Self-critique, honestly

- **The hook's central mechanism (a fixed absolute floor missing a real
  baseline regression) is deliberately narrow and specific**, the same
  way Chapter 6's structural-scoring-gap hook was narrower than "AI
  evaluation is hard" in general. This is a design choice, not an
  oversight — a precise, concrete failure mode teaches better than a
  vague one, and the lesson explicitly distinguishes this failure shape
  from Chapter 5's coverage-gap incident and Chapter 6's structural-gap
  incident, rather than blurring all three together.
- **The regression-gate code (`compute_regression()`,
  `gate_decision()`) is intentionally minimal** — a real production gate
  would also handle multi-run statistical significance (is a single
  0.15-point drop noise or signal across N cases, not just one
  aggregate score), per-cohort slicing (the FutureAGI source's own
  guidance, cited but not fully implemented in code), and integration
  with an actual CI runner. The lesson names these as real, adjacent
  concerns (Section 4's per-field-threshold discussion gestures at
  per-cohort slicing) without building full implementations of each,
  the same scoping discipline every prior chapter used to stay
  focused rather than building an entire production system in one
  lesson.
- **The project's grading is necessarily structural plus objectively-
  checkable architecture facts** (threshold-type assignment, regression
  computation, gate decision, baseline-update decision, incident
  classification), not fully semantic — for the same reason every prior
  chapter's project was. Part 1's reasoning field is intentionally
  open-ended, so `starter.py`'s self-check verifies completeness and the
  facts with one correct answer, not prose quality. `RUBRIC.md` requires
  human (or self-) judgment for that.
- **This chapter's code examples are real, tested Python, run against
  fixture score dictionaries this session, not a captured transcript
  from a live harness-and-judge run** — consistent with the Ollama
  disclosure below and stated directly in the lesson text. The
  comparison and gating arithmetic are genuinely verified; the specific
  baseline and candidate scores (Harrowgate's 88-to-71 drop, Vaultridge's
  and Marlstone's fixture numbers) are illustrative, not measured from a
  real production system, disclosed as exactly that.

## Fictional-org exclusion check, done explicitly

Checked against every org already used in this repo (Chapters 1-6) and
`ai-security-for-everyone`'s own exclusion list (per
`quality-audits/chapter-06-audit.md`), extending rather than restarting
the running check:

- **Already used in this repo (Chapters 1-6)**: Northfield Logistics/
  Wayfinder, ClearDesk, BillBuddy/Alderwood Utilities, PulseNews,
  BrightPath Tutoring, Solstice Realty, Anchorline Insurance, Cedarview
  Bank, Harborline Freight, Meridian Health Records, Fernbrook Municipal
  Services, Thornwell Brokerage/PortfolioPilot, Driftwood Grocers/
  SubSwap, Amberlea Dental Group/SmileLine, Ashford Parcel, Bellwood
  Health Clinic, Cranmoor Legal Aid, Windmere Retail, Oakstead Credit
  Union, Pinehaven Telecom, Rosewick Manufacturing, Talbridge
  University, Larkspur Outfitters/ReplyForge, Hollowridge Media/
  DraftDesk, Ferncroft Veterinary Clinics, Bramhall Home Services,
  Coldwater Kayak Co., Instep Footwear, Nettlewood Nonprofit Alliance,
  Sparrow Ridge Gaming, Vantage Point Automotive, Marrow & Finch Bakery
  Co., Hazelbourne Insurance Group/ClarityDraft, Gladstone Benefits/
  BenefitsBot, Thornbury Travel/TripCraft, Cattleman's Ridge Veterinary
  Supply, Ashgrove Property Management, Pinnacle Fitness Studios,
  Redshaw Auto Parts, Colby Creek Software, Fenwick Legal Services,
  Openfield Agriculture Co-op, Twin Rivers Grain Cooperative, Wrenfield
  Data Systems/ExpenseGuard, Sable Ridge Insurance/ClaimScribe,
  Copperfield Municipal Transit/RiderLine, Fairhaven Municipal Water
  Utility, Briarcliff Dental Group, Kestrel Peak Ski Resort, Oldfield
  Grain Exchange, Thistledown Home Health, Marchbanks Legal Aid Clinic,
  Corvid Bay Logistics, Elmsworth Community College, Cobalt Ridge
  Outdoor Gear/ReturnScout, Cascadeworks Software/TicketRecap,
  Alderbrook Restaurant Group/ReviewSense, Millbrook Public Library,
  Sunderland Youth Soccer League, Foxglove Botanical Gardens, Emberton
  Radio Network, Woodmere Senior Living, Quarrytown Auto Auction, Gantry
  Freight Brokers, Blythedale Museum of Natural History, Thornhollow
  Delivery Co-op/SupportScribe.
- **Already used in `ai-security-for-everyone`**: Waypoint/ReviewMate/
  AskHR, GreenCart/Aurora, ClaimsBot, MarketWatch, DocSummarizer,
  RecommendAI, OpsChat, VendorGate, LegalAssist, WarehouseBot, Meridian
  Home Warranty, Palisade Consumer Electronics, Cinderpeak Systems/
  Aegis Copilot, Grantham Municipal Services/CivicAssist, Fairmont
  Regional Airport Authority, Blackwood Actuarial Partners, Silvergate
  Credit Union, Northaven Utilities Cooperative, Castlebridge Legal
  Tech, Emberline Health Analytics, Duskwater Insurance Group,
  Fallowfield Robotics, Solstice Diagnostics/TriageAssist, Coppervale
  Underwriting/RiskPilot, Cardinal Peak Freight, Thistle & Vale Law,
  Brackenfield Analytics, Meridian Notes/Concierge, HelixCare Intake,
  Harbor Desk, PolicyPilot, TicketTriage, SummarizeBot, CodeReviewBot,
  QuickChat, PluginMarket, ResearchAssistant, InsightsRAG,
  FieldServiceBot.
- **New names introduced this session, checked against both lists above
  and confirmed clean**: Harrowgate Systems/ReleaseNote (lesson);
  Vaultridge Bank/DisputeDraft (exercises); Pemberton School District,
  Saltmere Marina Co-op, Ironwood Furniture Makers, Glasswing Publishing
  House, Thackeray Wealth Advisors, Dunmore Dairy Cooperative, Oberlin
  Ferry Authority, Brindlewood Pet Hospital Group (practice bank, 8
  orgs); Marlstone Logistics Network/DispatchBrief (project). Checked
  deliberately for near-collisions with existing names too (e.g.
  "Dunmore" vs. `ai-security-for-everyone`'s "Duskwater Insurance
  Group" — shared "Du-" prefix but different second syllable and
  distinct domain; "Oberlin" checked against this repo's "Oldfield" and
  "Openfield" — distinct root in every case; "Marlstone" checked against
  "Marrow & Finch," "Marchbanks," and "Thornwell/Thornbury/Thornhollow"
  — no shared root; an earlier draft of scenario 7's name, "Windale
  Ferry Authority," was rejected during drafting for being too close to
  this repo's existing "Windmere Retail" and replaced with "Oberlin
  Ferry Authority" before it was ever used in a file).

**11 new fictional orgs used this session** — the full list above, for
the next session's exclusion check to extend rather than restart.

## Source verification, done honestly

Every external source cited in `lesson.html` was fetched and read live
this session, none reused from a prior chapter's citation set:

| # | Source | Verified live this session |
|---|--------|------------------------------|
| 1 | Openlayer, "CI/CD Evaluation Gates: Block Merges When Models Fail" | Fetched and read live, clean. Direct source for the absolute-versus-relative threshold distinction and per-dimension gating framing. |
| 2 | FutureAGI, "LLM Regression Testing" (glossary) | Fetched and read live, clean. Direct source for the single-global-threshold failure mode and per-cohort/per-evaluator delta framing. |
| 3 | Braintrust, "LLM-as-a-judge vs human-in-the-loop evals: When to use each" | Fetched and read live, clean. Direct source for the judge-blocking-a-bad-update framing and the disagreement-routes-to-human-reviewer mechanism. |
| 4 | Inference.net, "AI Regression Testing for LLM Apps: How to Gate Prompts, Models, and Agents" | Fetched and read live, clean. Direct source for the CI-for-prompts pattern ("no merge without a passing regression suite") and the baseline-comparison framing. |
| 5 | OpenAI (developers.openai.com), Evals platform documentation | Fetched and read live via the redirected URL (see host-move note below), clean. Direct source for the Evals platform read-only/shutdown dates, re-verified fresh this session. |

All 5 sources returned clean, readable, on-topic live content this
session. One disclosed mechanical note: `platform.openai.com/docs/guides/evals`
returned an HTTP 301 to `developers.openai.com/api/docs/guides/evals` —
the same host-move direction Chapters 2, 4, and 5 have each
independently found for OpenAI documentation URLs before, followed and
disclosed rather than silently masked. One source considered and
dropped: a Medium article on promptfoo-based CI regression testing
returned an HTTP 403 (bot-protection gate) on fetch attempt — the same
failure mode Chapter 3's PromptLayer/Medium citation hit; not used as a
citation since it never returned readable content, and not counted
among the 5 verified sources above.

## Live-model-testing disclosure

Re-checked fresh this session, the same discipline as every prior
chapter: `curl` against Ollama's local endpoint. `GET /api/tags`
responded normally (`llama3.2:latest` confirmed installed). `POST
/api/chat` was given an 18-second timeout via `curl -m 18` and did not
return before the timeout expired (`curl` exit code 28) — identical to
every prior chapter's finding in this sandbox, with no exception yet,
now including this session's check for Chapter 7. This matters less
directly for this chapter than for Chapter 6: this chapter's own gate
logic operates on already-computed harness/judge scores rather than
requiring a fresh live model or judge call of its own, stated directly
in `lesson.html`'s own "A Note on This Chapter's Live-Testing
Limitation" section. Both tested code snippets
(`compute_regression()` and `gate_decision()`) were run for real this
session against fixture score dictionaries, not live harness or judge
output — the comparison and gating logic are real, executed, and
verified; the input data they operate on is disclosed as an
illustrative fixture, not a captured live generation.

## Honest gaps and limitations

- **The regression-gate code is intentionally minimal**, as noted in
  the self-critique above — no statistical-significance testing across
  multiple cases, no full per-cohort slicing implementation, no actual
  CI-runner integration. The lesson names these as real, adjacent
  engineering concerns without building complete implementations of
  each, consistent with every prior chapter's scoping discipline.
- **This chapter's code examples are real, tested Python run against
  fixture data this session, not a captured transcript from a live
  harness-and-judge run** — consistent with the Ollama disclosure above
  and stated directly in the lesson text.
- **A pre-existing, unrelated staleness issue was found and fixed this
  session, outside `chapters-data.js`**: `index.html`'s own hero-stats
  block ("N of 13 chapters live," "N of 6 modules complete") and its
  "All Chapters" section intro paragraph had not been updated since an
  earlier session — they still read "4 of 13 chapters live" and
  described "Chapters 1-4... Chapters 5-13... scaffolded," despite
  Chapters 5 and 6 having shipped in the two sessions since. Fixed this
  session alongside Chapter 7's own registration: hero stats now read
  "7 of 13" and "3 of 6," and the intro paragraph correctly describes
  Chapters 1-7 as live and Module 3 as complete. This is a different
  gap from the `chapters-data.js` `path`-entry gap Chapter 6's session
  found and fixed for Chapter 5 — that was a broken navigation link;
  this was stale display copy that didn't affect navigation — but the
  same "don't assume, verify" discipline applies, so it's disclosed
  here rather than silently patched.
- **Chapters 5 and 6's own registration entries in `assets/
  chapters-data.js` and `docs/curriculum/index.html` were re-verified
  this session before Chapter 7's own entry was added**, per this
  chapter's build brief. Both were confirmed intact and correctly
  marked "Live" with working `path`/`href` values — the gap Chapter 6's
  session found and fixed (Chapter 5's missing `path`) was not
  reintroduced.
- **Module 3's combined assessment ("build-and-run an evaluation
  harness against a provided pipeline") was evaluated for this session
  and explicitly deferred, not built.** See the "Module 3 assessment
  decision" section below for the full reasoning.

## Module 3 assessment decision

`docs/curriculum/CURRICULUM_MAP.md` states Module 3's assessment as
"build-and-run an evaluation harness against a provided pipeline" — a
hands-on lab, not a written exam, unlike Module 2's assessment shape.
Chapters 5 and 6 each explicitly deferred building this, noting it
would likely become fully buildable once Chapter 7 existed. It is now
buildable in principle: all three chapters' methods (Chapter 5's
harness, Chapter 6's judge and human-review policy, Chapter 7's
regression gate) exist and could combine into one assessment artifact.

**Decision: defer again this session, explicitly, not silently.**
Reasoning:

1. **Different artifact shape than anything this repo has built yet.**
   Module 2's combined exam was a written exam — the same
   `assessments/written-exams/` pattern this repo already has tooling
   and structure for. A "build-and-run" hands-on lab needs a
   genuinely new artifact shape: a provided, deliberately imperfect
   pipeline (fixture code the learner runs against, not just reads), a
   golden set for it, a planted regression to catch, and an answer key
   that checks whether the learner's harness-plus-judge-plus-gate
   actually caught it — closer in shape to `exercises/` or `project/`
   scaffolding than to `assessments/written-exams/`, and there's no
   existing `assessments/` subfolder built for that shape yet
   (`architecture-challenges/`, `interview-questions/`, `quizzes/`, and
   `answer-keys/` all still hold only `.gitkeep`).
2. **This session's own scope was already full.** Building Chapter 7
   itself — lesson, quiz, 8 exercises, 8 practice scenarios, 8 interview
   questions, a full project, and this audit, plus the citation and
   Ollama re-verification discipline every chapter requires — is a
   complete one-chapter session on its own, consistent with this
   course's stated "one chapter at a time, validated before scaling"
   discipline. Bolting on a second, structurally new deliverable in the
   same pass risks under-building both.
3. **Precedent**: Chapter 3's own audit modeled exactly this kind of
   honest deferral for Module 2's exam (built one session later, once
   Chapter 4 existed), and Chapters 5 and 6 both modeled it again for
   this same Module 3 assessment. Deferring a second time, now with a
   concrete reason tied to the artifact's actual shape rather than "not
   enough chapters exist yet," continues that same discipline rather
   than treating deferral as indefinite avoidance.

**Recommendation for the next session that picks this up**: design the
"provided pipeline" as a small, deliberately flawed fixture (a few
Python functions simulating a model-under-test with a planted
regression baked into its fixture output), a small golden set for it, a
reference harness+judge+gate the learner assembles or extends, and an
answer key checking whether the learner's assembled system correctly
flags the planted regression — scoped and self-checked the same way
this chapter's own `project/` is, just spanning all three Module 3
chapters' methods instead of one.

## Local validation run this session

```
bash scripts/local_check.sh
```

All 6 checks passed: required folders present; no placeholder text;
Python syntax clean; every `exercises/solution.py`, `practice/
solution.py`, and `project/solution.py` across all seven built chapters
ran to completion with a perfect/passing score and no traceback; JS
syntax valid and every `chapters-data.js` path (including this
chapter's newly added `path`) resolves; no likely secrets found.

## Overall assessment

Chapter 7 meets the ecosystem's chapter-completion bar and completes
Module 3. Its central finding — that a working harness (Ch. 5) and a
calibrated judge with a human-review policy (Ch. 6) can both do their
jobs correctly and a real regression can still ship, because nothing
compared the result to the right baseline — is grounded in 5 sources
verified live this session (all 5 returning clean, on-topic content;
one known host-move followed and disclosed; one bot-gated source
considered and correctly excluded rather than cited through a failed
fetch), a fresh, honestly disclosed Ollama re-check with the same
persistent `/api/chat` timeout every sibling chapter has independently
found, a fictional-org set (11 new orgs) checked against the full
running exclusion list before use, every `solution.py` scoring
perfectly when run for real, a real, gradeable project extending
Chapters 5-6's project shape to this chapter's own regression-gate
design method, a genuinely new (not silently reused) OpenAI Evals
deprecation re-verification carried forward as a vendor-neutrality
caveat, a pre-existing stale-copy gap on the homepage found and fixed
alongside this chapter's own registration, and an explicit, reasoned
deferral of Module 3's combined "build-and-run" assessment rather than
either silently skipping it or under-building it in the same pass as
this chapter.
