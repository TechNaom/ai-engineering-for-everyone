# Chapter 6 Quality Audit: LLM-as-Judge and Human-in-the-Loop Evaluation

Self-audit, done honestly per the ecosystem's standing discipline: call
out real gaps, don't self-certify. Everything in this chapter —
`lesson.html`, `quiz.html`, `exercises/`, `practice/`, `project/`,
`interview-questions.md`/`.html`, and this audit — was authored fresh
this session, in one pass, continuing Module 3 after Chapter 5.

## Structural checklist

- [x] Hook grounded in a concrete, realistic production failure
      (Cascadeworks Software's TicketRecap: a working Chapter 5-style
      golden-set harness reports a perfect 1.0 score after a prompt
      change, while the free-text summary field it never had a scoring
      method for silently degrades into unhelpful, terse boilerplate).
      This is a genuinely distinct failure shape from Chapter 5's own
      Sable Ridge hook — not a coverage gap in a working measurement
      (too few golden-set cases), but a **structural scoring gap**: an
      entire field with no deterministic or non-deterministic scoring
      method at all, which the lesson makes explicit in its own
      contrast section.
- [x] Explicitly resolves, rather than re-teaches, the gap Chapter 5's
      own lesson named and deliberately left open — `lesson.html`
      quotes Chapter 5's exact scope statement ("this chapter
      deliberately does not build an LLM-as-judge scorer... that
      calibration work is Chapter 6's job") and Section 2 states the
      Module 3 boundary from this chapter's side, matching Chapter 5's
      boundary box from the other side.
- [x] Teaches the core mental shift (deterministic scoring is exhausted
      first; a judge is a fallback, not a default) with a concrete test
      for "genuinely can't work," directly reusing Chapter 5's own
      scoring toolkit as the first thing to rule out.
- [x] Teaches rubric design (anchored levels, not a bare "rate this"
      prompt), judge-model choice (a distinct model from the generator,
      grounded in Amazon Bedrock's documented two-model evaluation
      architecture), and all four named judge failure modes
      (self-preference, position, verbosity, drift), each grounded in a
      live-verified source with a direct quote, not an assertion.
- [x] Teaches judge calibration as a measured process (a human-labeled
      reference set, a computed agreement rate, a stated trust bar) with
      a real, tested `judge_agreement_rate()` function, not just a
      concept description.
- [x] Teaches human-in-the-loop review as a deliberately sized,
      cost-aware policy (priority sampling on documented trigger types,
      a random baseline sample as a backstop, not the primary
      mechanism) with a real, tested `route_for_human_review()`
      function, and explicitly frames the cost/latency trade-off rather
      than treating "add human review" as free.
- [x] Explicit contrast section (Section 10) naming all four evaluation
      mechanisms now taught across this course (Chapter 3's before/
      after check, Chapter 5's deterministic harness, this chapter's
      judge, this chapter's human-in-the-loop review) at their real
      cost/scale trade-off, directly per the build brief's requirement
      to contrast against Chapter 3's human-scale check as a different
      automation level, not just against Chapter 5.
- [x] A repeatable, eight-step method as an ordered checklist, mirroring
      Chapters 2-5's own numbered methods.
- [x] Builder thought-process box and points-to-remember recap, both
      present and chapter-specific (checked directly against Chapter
      5's version, not copy-pasted with find-and-replace).
- [x] 8 exercises (5 production-gear: judge calibration arithmetic, a
      trust-bar decision, human-review sampling arithmetic, escalation
      trigger classification, method ordering), on a fresh scenario
      (Alderbrook Restaurant Group/ReviewSense) distinct from the
      lesson's. Ran `exercises/solution.py` this session: **21/21**.
      `exercises/starter.py` runs cleanly to a 0/21 report with no
      traceback.
- [x] 8 practice scenarios across 8 fresh fictional orgs (6 concept/
      judgment scenarios plus 2 marked production-gear, the same ratio
      Chapter 5's practice bank used). Ran `practice/solution.py` this
      session: **8/8**. `practice/starter.py` runs cleanly to a 0/8
      report with no traceback.
- [x] 8 interview questions across all 4 levels (2 each), grounded in
      TicketRecap's actual incident mechanics and the four named bias
      types, each with a strong answer, red flag, follow-up, and what it
      proves.
- [x] A real, gradeable project (not a preview placeholder) —
      **Calibrate a Judge and Design Human-in-the-Loop Review for
      SupportScribe** (Thornhollow Delivery Co-op), a sixth distinct
      project shape after Chapters 1-5's, applying this chapter's full
      method (rubric design, judge-model choice, calibration arithmetic,
      bias identification from real incident data, human-review
      sampling and escalation design) to a system the lesson never
      showed the answer for. Ran `project/solution.py` this session:
      **10/10** structural checks, argued to score 20/20 against
      `RUBRIC.md`. `project/starter.py` runs cleanly to a 0/10 report
      with no traceback.

## Fictional-org exclusion check, done explicitly

Checked against every org already used in this repo (Chapters 1-5) and
`ai-security-for-everyone`'s own exclusion list (per
`quality-audits/chapter-04-audit.md`), extending rather than restarting
the running check:

- **Already used in this repo (Chapters 1-5)**: Northfield Logistics/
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
  Outdoor Gear/ReturnScout.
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
  and confirmed clean**: Cascadeworks Software/TicketRecap (lesson);
  Alderbrook Restaurant Group/ReviewSense (exercises); Millbrook Public
  Library, Sunderland Youth Soccer League, Foxglove Botanical Gardens,
  Emberton Radio Network, Woodmere Senior Living, Quarrytown Auto
  Auction, Gantry Freight Brokers, Blythedale Museum of Natural History
  (practice bank, 8 orgs); Thornhollow Delivery Co-op/SupportScribe
  (project). Checked deliberately for near-collisions with existing
  names too (e.g. "Emberton" vs. `ai-security-for-everyone`'s
  "Emberline Health Analytics" — different word and different domain;
  "Thornhollow" vs. this repo's "Thornwell"/"Thornbury" and
  `ai-security-for-everyone`'s "Thistle & Vale" — distinct root word in
  every case).

**11 new fictional orgs used this session** — the full list above, for
the next session's exclusion check to extend rather than restart.

## Source verification, done honestly

Every external source cited in `lesson.html` was fetched and read live
this session, none reused from a prior chapter's citation set:

| # | Source | Verified live this session |
|---|--------|------------------------------|
| 1 | Deepchecks, "What Is LLM-as-a-Judge Calibration? Power & Limits" | Fetched and read live, clean. Direct source for the calibration mechanism, the "gold standard dataset" framing, and the position-bias, verbosity-bias, and drift quotes. |
| 2 | Self-Preference Bias in LLM-as-a-Judge (arXiv 2410.21819) | Fetched via the abstract page live, clean. Academic paper — direct source for the self-preference-bias claim and its perplexity/familiarity mechanism. Note: the PDF version of this paper returned unparseable binary content on first fetch attempt; the abstract page (`arxiv.org/abs/2410.21819`) was fetched instead and returned clean, readable text — disclosed here rather than silently switching sources without noting the first attempt failed. |
| 3 | Confident AI, "Human-in-the-Loop Workflows for AI Agent Evaluation" | Fetched and read live, clean. Direct source for the priority-sampling trigger list and the "random sampling only as a backstop" framing. |
| 4 | Braintrust, "How to run human-in-the-loop evals for LLM apps" | Fetched and read live, clean. Direct source for the "50 to 100 traces per week" sampling-volume guidance. |
| 5 | Databricks, "What is Human-in-the-Loop (HITL)?" | Fetched and read live, clean. Direct source for the cost/latency trade-off framing and the confidence-threshold escalation mechanism. |
| 6 | Amazon Web Services, "Evaluate model performance using another LLM as a judge" (Bedrock docs) | Fetched and read live, clean. Direct source for the two-model (generator/evaluator) architecture and the custom-metric-as-rubric framing. |

All 6 sources returned clean, readable, on-topic live content this
session — no 403s, no dead links, no host-migration redirects this
time. The one disclosed hiccup: source 2's PDF fetch returned binary
content the fetch tool couldn't parse; the same paper's abstract page
was fetched instead and returned clean text, used as the citation
target in `lesson.html` — a different failure mode from a dead or
gated source, and disclosed as such rather than silently worked around.

## Live-model-testing disclosure

Re-checked fresh this session, the same discipline as every prior
chapter, and — per the build brief — this check matters even more here
than for Chapter 5, since an LLM-as-judge needs a real model call
twice over (once to generate, once to judge): `curl` against Ollama's
local endpoint. `GET /api/tags` responded normally (`llama3.2:latest`
confirmed installed). `POST /api/chat` was given an 18-second timeout
via `curl -m 18` and did not return before the timeout expired (`curl`
exit code 28) — identical to every prior chapter's finding in this
sandbox, with no exception yet. This is stated directly in
`lesson.html`'s own "A Note on This Chapter's Live-Testing Limitation"
section. This chapter's two tested code snippets
(`judge_agreement_rate()` and `route_for_human_review()`) were run for
real this session against fixture score lists and fixture case
dictionaries, not live judge output — the calibration math and routing
logic are real, verified, executed code; the input data they operate on
is disclosed as an illustrative fixture, not a captured live
generation.

## Honest gaps and limitations

- **The project's grading is necessarily structural plus objectively-
  checkable architecture facts (bias identification, escalation
  classification), not fully semantic**, for the same reason every
  prior chapter's project was — the rubric-writing and judge-choice
  reasoning fields are intentionally open-ended, so `starter.py`'s
  self-check verifies completeness and the facts with a single correct
  answer, not prose quality. `RUBRIC.md` requires human (or self-)
  judgment for that.
- **This chapter's code examples (`judge_calibration.py`,
  `human_review_router.py` in the lesson; the exercises/practice/
  project Python files) are real, tested Python run against fixture
  data this session, not a captured transcript from a live judge model
  call** — consistent with the Ollama disclosure above and stated
  directly in the lesson text. The calibration arithmetic and routing
  logic are genuinely verified; the specific fixture numbers (judge
  scores, human scores, case volumes) are illustrative, not measured
  from a real production system, and this is disclosed plainly rather
  than implied otherwise.
- **`assets/chapters-data.js` was found to be missing a `path` entry
  for Chapter 5 entirely** — a real, pre-existing gap from an earlier
  session's Chapter 5 build (Chapter 5 was live in the file system but
  not linked from the site's navigation, sidebar, or homepage). Fixed
  this session alongside registering Chapter 6, since leaving Chapter 5
  unreachable while making Chapter 6 reachable would have created a
  broken navigation state — Chapter 5's own `lesson.html` content was
  not touched, only its registration entry in `chapters-data.js` and
  its roadmap card in `docs/curriculum/index.html` (previously reading
  "Chapter 5 — Soon" with no `href`, despite the chapter being fully
  built). Disclosed here rather than silently fixed without a note.

## Local validation run this session

```
bash scripts/local_check.sh
```

All 6 checks passed: required folders present; no placeholder text;
Python syntax clean; every `exercises/solution.py`, `practice/
solution.py`, and `project/solution.py` across all six built chapters
ran to completion with a perfect/passing score and no traceback; JS
syntax valid and every `chapters-data.js` path (including this
chapter's newly added `path` and Chapter 5's newly added `path`)
resolves; no likely secrets found.

## Overall assessment

Chapter 6 meets the ecosystem's chapter-completion bar and continues
Module 3. Its central finding — that a Chapter 5-style harness can be
built correctly and still report a false "all clear" when an entire
field has no scoring method at all, and that resolving this requires a
calibrated judge backstopped by a deliberately sampled human-in-the-loop
policy, not either mechanism alone — is grounded in 6 sources verified
live this session (all 6 returning clean, on-topic content; one
disclosed PDF-parsing hiccup on an otherwise-clean academic source,
worked around by fetching the same paper's abstract page instead), a
fresh, honestly disclosed Ollama re-check with the same persistent
`/api/chat` timeout every sibling chapter has independently found, a
fictional-org set (11 new orgs) checked against the full running
exclusion list before use, every `solution.py` scoring perfectly when
run for real, and a real, gradeable project extending Chapter 5's
project shape to this chapter's own judge-calibration and human-review
design method.
