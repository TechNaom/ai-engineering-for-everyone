# Chapter 12 Quality Audit: Observability for LLM Systems

Self-critique written the same session this chapter was built, following
the same honest-audit format as `quality-audits/chapter-01-audit.md`
through `quality-audits/chapter-11-audit.md`. This chapter **completes
Module 5 (Shipping and Operating LLM Systems)** — a direct continuation
of Chapter 11's own opening of Module 5, not a new module boundary.

## What this chapter actually teaches, and what it deliberately doesn't

Chapter 11 taught how a *change* reaches production safely (shadow,
canary, rollback, config-vs-code separation). This chapter opens by
naming a genuinely different, but connected, question: once a change is
live, how does a team actually see what it's doing. It stays specifically
on observability mechanics: structured logging for LLM calls (a real,
defined schema — prompt version, model version, latency, cost, status, a
bounded output excerpt, and a request ID), distributed tracing across a
multi-step pipeline (per-step spans correlated under one request ID,
plus internal-consistency validation of a trace's own span ordering),
and predictive monitors (built on a real trend, not just a point-in-time
threshold, catching a developing problem before it becomes a full
outage). It deliberately does **not** rebuild Chapter 5's evaluation-
harness argument (offline quality measurement against a curated golden
set, before a change ships) or Chapters 8-9's cost/latency-measurement
arguments (why cost-per-request and TTFT/TTLT matter, and how to measure
them once in a focused benchmark) under a new name — all three are named
honestly, in one contained side note in Section 2, as adjacent-but-
distinct, with one explicit, legitimate connection kept (Chapter 11's own
canary decision rule needs the real error-rate and latency signals this
chapter's logging and tracing produce) rather than any of them being
silently re-derived.

## Self-critique, honestly

- **The hook (Thorncastle Digital Commerce/TicketFlow) is a genuinely
  observability-shaped incident, distinct from Chapters 1-11's own
  hooks**: no structured logging (a flat, unstructured text line per
  request with no schema, no prompt/model version, no request
  correlation), no distributed tracing (three services logging
  independently with nothing tying them together, forcing six hours of
  manual replay to localize a real cause), and no predictive monitoring
  (a flat hourly aggregate error-rate dashboard that never moved because
  the real failure mode — a technically-successful-but-degraded
  response — was never erroring in the first place). This is a different
  failure shape from every prior chapter's hook: not a bad deploy
  (Chapter 11's RecapCast), not an unmeasured cost or latency problem
  (Chapters 8-9), and not a reliability cascade (Chapter 10's Pikeman) —
  TicketFlow's incident is entirely about a live system nobody could
  actually *see* clearly enough to diagnose or predict, even though every
  individual piece of it (three services, a dashboard) technically
  existed.
- **The incident's specific numbers (roughly forty hours before
  detection, six more hours of manual replay) are illustrative fixture
  numbers for a fictional scenario, not a captured real incident or a
  benchmark measurement** — disclosed here directly, the same
  fixture-data pattern every prior chapter's hook has used. What *is*
  real and separately, clearly labeled is the live Ollama-measured
  structured log entry and traced pipeline below.
- **This chapter's live Ollama test fit its own subject directly, and
  the fit was exact rather than adapted.** Unlike Chapter 11's own
  session (which had to find an indirect fit for a subject — routing and
  decision logic — that doesn't naturally produce raw call data), this
  chapter's subject (structured logging and distributed tracing) maps
  onto a real Ollama call almost exactly: Part A wrapped one real
  `/api/chat` call in `build_structured_log_entry()` and confirmed every
  field the schema requires was actually captured, including a genuine,
  disclosed cold-reload detail (`ollama_load_duration_ms: 32614.7`) that
  explained why that specific call's latency was unusually high — exactly
  the kind of context a flat log line would have thrown away. Part B ran
  TicketFlow's own three-step shape (extract intent, look up account
  context, draft reply) as three real, sequential live calls and traced
  them with `record_span()`/`validate_trace_span_ordering()`, producing a
  real, useful finding: `draft_reply` alone was 55% of total pipeline
  time (7832.5ms of 14,228.4ms), more than the other two steps combined
  — a genuine "you couldn't see this without tracing" result, not a
  contrived one.
- **A real, disclosed limitation in the live test**: Ollama's `/api/chat`
  needed a fresh model reload on both of this session's first two
  isolated calls (45.08s and 38.76s total, dominated by 43.77s and
  32.61s of `load_duration` respectively), but ran fully warm with zero
  reload across all three calls of the traced pipeline test moments
  later — a real, observed pattern (the model appears to unload between
  calls when idle on this machine) disclosed honestly in both the lesson
  and here, not smoothed over or presented as if every call ran under
  identical conditions.
- **All three core code examples
  (`build_structured_log_entry()`/`log_entry_completeness_check()`,
  `record_span()`/`validate_trace_span_ordering()`,
  `trend_slope()`/`predictive_alert_decision()`/`is_cost_anomaly()`) were
  written as small, real, dependency-free Python functions and exercised
  against multiple real test cases before being written into the
  lesson** — not written to look plausible and left untested. Specifics
  disclosed in the lesson itself: the logging functions tested against a
  fully complete entry, an entry missing two of eight fields, and
  TicketFlow's own actual unstructured shape (all eight fields correctly
  flagged missing); the tracing functions tested against a clean
  3-span trace, an overlapping-siblings trace, and a child-span-outliving-
  its-parent trace (3/3 correctly flagged or cleared); the predictive-
  alerting functions tested against a flat window, a genuinely rising-
  but-still-under-ceiling window, and an already-over-ceiling window
  (3/3 correctly classified `"ok"`/`"watch"`/`"alert"`), plus a cost-
  anomaly z-score check at two real magnitudes. The exercises/practice/
  project's own versions of these same functions were separately run to
  verify perfect/passing scores (below).
- **Vendor-neutrality discipline was applied deliberately**, per the
  handoff brief's own explicit instruction for this chapter. Six sources
  were cited across four independent origins: OpenTelemetry (a CNCF-
  hosted, vendor-neutral open standard) for both the trace/span
  definition and the structured-log definition; Google's SRE book
  (methodology, not a product) for the symptom-versus-cause and
  predictive-monitoring argument; and two different named vendors
  (Datadog, cited twice for APM tracing and LLM-specific observability;
  Grafana, for baseline alert-rule mechanics) for concrete
  implementations. No single vendor's dashboard is presented anywhere in
  the lesson as if it were the general pattern.
- **A real limitation, disclosed rather than hidden**: one candidate
  source (OpenTelemetry's own GenAI semantic-conventions page,
  `opentelemetry.io/docs/specs/semconv/gen-ai/`) was fetched and found to
  be only a redirect notice pointing at a separate GitHub repository, with
  no actual attribute-level content on the page itself — it was dropped
  rather than cited from a page that didn't actually contain the claimed
  content, and OpenTelemetry's own general logs-concept page was used
  instead for the structured-logging argument, which did return full,
  relevant content on fetch.

## Fictional-org exclusion check, done explicitly

Checked against every org already used in this repo (Chapters 1-11) and
`ai-security-for-everyone`'s own exclusion list (per
`quality-audits/chapter-11-audit.md`), extending rather than restarting
the running check:

- **Already used in this repo (Chapters 1-11)**: Northfield Logistics/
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
  Delivery Co-op/SupportScribe, Harrowgate Systems/ReleaseNote,
  Vaultridge Bank/DisputeDraft, Pemberton School District, Saltmere
  Marina Co-op, Ironwood Furniture Makers, Glasswing Publishing House,
  Thackeray Wealth Advisors, Dunmore Dairy Cooperative, Oberlin Ferry
  Authority, Brindlewood Pet Hospital Group, Marlstone Logistics
  Network/DispatchBrief, Kettleford Analytics/InsightLoop, Vesterly
  Mutual Insurance/ClaimLine, Juniper Hollow Landscaping, Lindenmoor
  Realty Group, Underpass Regional Freight, Yarrowfield Veterinary
  Clinic, Zenith Coastal Aquarium, Ridgemont Public Library, Grovewell
  Bicycle Works, Ivywell Senior Care Network, Quorum Health Diagnostics
  Network/PanelBrief, Verdigris Health Systems/TriagePath, Ondermoor
  Freight Exchange/LoadCast, Nightjar Community Radio, Quillstone
  Architecture Studio, Basilwood Drone Surveys, Larchmoor Craft
  Brewery, Vulpine Wildlife Sanctuary, Innisfree Boatyard, Halloway
  Waterworks Cooperative, Tanglewild Dry Cleaners, Girandole Regional
  EMS Network/DispatchAssist, Pikeman Freight Underwriters/BindLine,
  Loxley Community Bank/LedgerAssist, Wetherby Textile Mills, Farleigh
  Orchards, Duncliffe Media Group, Crowmarsh Analytics, Stonecrop
  Veterinary Labs, Halcombe Ferry Lines, Wickmoor Underwriters,
  Barrowfield Machine Works, Corrigan Steelworks/LineWatch, Pellham
  Shipping/RouteBrief, Hartwell Sports Media/RecapCast, Cobblestone
  Grocers/AisleAssist, Widmore Freight Exchange, Applecross Dental
  Group, Fintry Credit Union, Duskgrove Regional Airport Authority,
  Rutherglen Water Authority, Kellbrook Public Library, Winterholt
  Senior Living, Norwynn Auto Auction, Vellcross Pharmacy Network/
  RefillNote.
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
  and confirmed clean (compiled every existing org-name word from both
  lists into a set and checked each candidate's own distinctive root word
  for any overlap before use, zero matches for every one)**: Thorncastle
  Digital Commerce/TicketFlow (lesson); Galewood Freight Solutions/
  DispatchNote (exercises); Foxhaven Municipal Court System/DocketBrief,
  Wrensdale Retail Analytics/MetricNote, Calderleigh Home Insurance/
  PolicyDraft, Marlowfield Manufacturing/PartsBrief, Sorrelfield Grain
  Traders/TradeNote, Nettlebrook Community Bank/TransferAssist,
  Amberglass Optical Retailers/LensAdvisor, Hollowmere Legal Partners/
  BriefDraft (practice bank, 8 orgs); Thistlecombe Regional Health
  Network/IntakeNote (project); Faircross Multi-Region Retail Holdings/
  OpsBrief (Module 5's own combined assessment). Deliberately favored
  fully distinct, unused-elsewhere roots ("Thorncastle," "Galewood,"
  "Foxhaven," "Wrensdale," "Calderleigh," "Marlowfield," "Sorrelfield,"
  "Nettlebrook," "Amberglass," "Hollowmere," "Thistlecombe," "Faircross")
  over any name sharing a root with an existing org from either list.

**12 new fictional orgs used this session** (11 for the chapter itself
plus 1 for Module 5's own combined assessment) — the full list above,
for the next session's exclusion check to extend rather than restart.

## Source verification, done honestly

Every external source cited in `lesson.html` was fetched and read live
this session, on **2026-08-22**, none reused from a prior chapter's
citation set without re-verifying:

| # | Source | Verified live this session |
|---|--------|------------------------------|
| 1 | OpenTelemetry, Traces | Fetched and read live, clean. Direct, vendor-neutral standard source for Section 4's trace/span definition — a trace represents "the path of a request through your application," built from spans as "the building blocks of Traces." |
| 2 | OpenTelemetry, Logs | Fetched and read live, clean. Direct, vendor-neutral standard source for Section 3's structured-vs-unstructured logging argument — a structured log has "a defined, consistent schema or typed fields," and "a log encoded as JSON is not automatically 'structured.'" |
| 3 | Google SRE Book, Monitoring Distributed Systems | Fetched and read live, clean. Direct source for Section 5's predictive-versus-reactive monitoring argument — monitoring should answer "what's broken, and why," and for imminent problems, "black-box monitoring is fairly useless." |
| 4 | Datadog, Distributed Tracing (APM) | Fetched and read live, clean. Vendor implementation cited alongside OpenTelemetry's standard for Section 4's balance — tracing lets a team "query and visualize end-to-end traces across distributed services." |
| 5 | Grafana, Alert rules | Fetched and read live, clean. Vendor implementation of Section 5's baseline threshold-alerting mechanic, contrasted against this chapter's own trend-based predictive check — an alert rule needs "an alert condition (the threshold)" plus "a duration." |
| 6 | Datadog, LLM Observability | Fetched and read live, clean. A second, LLM-pipeline-specific vendor implementation for Section 5's trend-tracking argument — captures "tokens, error information, and latency" per call, and traces "a predetermined LLM workflow... a grouping of LLM calls." |

All 6 sources returned clean, readable, on-topic live content this
session. One other candidate fetch was attempted and dropped, disclosed
rather than silently abandoned: OpenTelemetry's own GenAI semantic-
conventions page (`opentelemetry.io/docs/specs/semconv/gen-ai/`) returned
only a redirect notice pointing at a separate GitHub repository, with no
actual attribute-level content on the page itself — it was not cited, and
OpenTelemetry's general logs-concept page (source 2 above) was used
instead for the structured-logging argument, which returned full,
relevant, on-topic content.

## Live-model-testing disclosure

Re-checked fresh this session: `curl -m 8 http://localhost:11434/api/tags`
responded normally, confirming the installed model
(`llama3.2:latest`). `/api/chat` needed a fresh model reload on both of
the session's first two isolated calls — 45.08s total (43.77s
`load_duration`) for a warmup call, then 38.76s total (32.61s
`load_duration`) for the structured-logging test call a few minutes
later — but ran fully warm, with zero reload, across all three sequential
calls of the traced-pipeline test that followed immediately after. This
is a real, disclosed pattern (the installed model appears to unload
between calls on this machine when idle), not smoothed into a single
uniform "warm" or "cold" narrative.

This chapter's subject fit a live test directly, and both parts of the
handoff brief's suggestion were attempted for real, not just one:

**Part A — a real call wrapped in this chapter's own structured log
entry.** One real `/api/chat` call was passed into
`build_structured_log_entry()`. Every field the function's schema
requires was correctly captured on a real call, including
`latency_ms: 38761.0`, `prompt_tokens: 37`, `completion_tokens: 36`, the
real model name, a bounded 200-character output excerpt, and the
disclosed `ollama_load_duration_ms: 32614.7` detail (added as extra
context beyond the minimum schema) that explains why this specific call's
latency was unusually high — exactly the kind of diagnostic context
TicketFlow's own flat "reply drafted, 38.8s" log line would have thrown
away entirely. `cost_usd` was recorded honestly as `0.0` (a local model's
real marginal cost per call), not a fabricated hosted-provider price for
a call that was never billed.

**Part B — a real 3-step pipeline, traced.** TicketFlow's own extract-
intent/lookup-context/draft-reply shape was run as three real, sequential
live calls, each one's real output feeding the next one's prompt, with
real per-step timestamps fed into `record_span()` and checked with
`validate_trace_span_ordering()`. All three ran warm (no reload) with
real results: `extract_intent` 3356.8ms, `lookup_account_context`
3039.1ms, `draft_reply` 7832.5ms — total pipeline time (14,228.4ms)
exactly equaled the sum of the three spans, confirming a genuinely
sequential pipeline with zero unaccounted gaps, and
`validate_trace_span_ordering()` returned zero violations, confirming the
trace's own internal consistency. The real finding: `draft_reply` alone
was 55% of total pipeline time, more than the other two steps combined —
a genuine localization result a single aggregate latency number could
never have shown, demonstrated against real numbers rather than asserted
in the abstract.

The exercises/practice/project/assessment's own log-completeness,
trace-ordering, predictive-alert, and cost-anomaly functions were
executed for real this session and their solution files verified to
score perfectly (exercises: 17/17; practice: 8/8; project: 9/9
structural checks; Module 5 combined assessment: 5/5), and the lesson's
own three code examples were separately run against multiple real test
scenarios each, described in full in the lesson text and in the
self-critique above.

## Local validation run this session

```
bash scripts/local_check.sh
```

All 6 checks passed: required folders present; no placeholder text;
Python syntax clean across all `chapters/**/*.py` files; every
`exercises/solution.py`, `practice/solution.py`, and `project/
solution.py` under `chapters/` (including Chapter 12's own three) ran
without error; JS syntax clean and every chapter `path`/module
`examPath` in `assets/chapters-data.js` resolves to a real file
(including Chapter 12's newly-added `path`); no likely secrets found.

## Registration and site-staleness check, done before adding Chapter 12

Per this course's own standing discipline, all four locations named in
the handoff brief were checked independently this session, before adding
Chapter 12's own entries — not assumed clean because a recent session
found them clean, and not skipped because "Chapter 11's session already
checked most of these":

- **`assets/chapters-data.js`**: Chapter 11's entry already had a
  correct `path` (confirmed, no fix needed). Chapter 12's own entry
  existed as a placeholder with no `path` (expected, since it hadn't
  shipped yet) and was given one this session; the file's own header
  comment was also updated from "Chapter 11 (Module 5, in progress)" to
  "Chapters 11-12 (Module 5, complete)."
- **`index.html`**: hero stats correctly read "11 of 13 chapters live" /
  "4 of 6 modules complete," and the "All Chapters" intro paragraph
  correctly described Chapters 1-11 as live and Module 5 as started (not
  complete) with Chapter 11 alone — **already current, no staleness
  found**, updated this session only to reflect Chapter 12's own addition
  (12 of 13, 5 of 6 modules complete, and Module 5 now named complete
  with both chapters and its own combined assessment).
- **`docs/curriculum/index.html`**: both the chapter-card grid (Chapter
  11 correctly marked "Live" with a working link, Chapter 12 correctly
  marked "Soon" with no link) and the page's own separate
  `<p class="lede">` summary paragraph below the grid (correctly
  describing Chapters 1-11 as live and Module 5 as started, not
  complete) were **already current for the pre-Chapter-12 state, no
  pre-existing staleness found**. Updated this session, as routine
  registration work (not a staleness fix), for Chapter 12's own addition:
  the chapter-card moved from "Chapter 12 — Soon" with no link to
  "Chapter 12 — Live" with a working link, and the lede paragraph's own
  count was updated from "Chapters 1-11 are live" to "Chapters 1-12 are
  live," naming Module 5 as now fully complete including its own
  combined assessment.
- **`README.md`**: the "Current status" section correctly read "Chapters
  1-11 are live... Module 5... has started with Chapter 11," matching
  reality — **already current, no staleness found**. Updated this session
  only to add Chapter 12's own line and name Module 5 as fully complete.

**No staleness gap was found in any of the four locations this session**
— the second consecutive session (after Chapter 11's own) with this
result, following two straight sessions (Chapter 6, Chapter 7) and one
double-gap session (Chapter 10) that each found and fixed a real,
previously-undetected gap. This still does not mean the check can be
skipped in a future session — it continues to confirm the handoff
brief's own standing point: a clean result in one or two sessions in a
row is not evidence a later session's gap can't exist, since gaps have
appeared in different locations across different sessions with no
consistent pattern. Each location was still checked independently and
directly this session, not assumed clean by inference from Chapter 11's
own clean result.

## Module 5 combined-assessment decision

`docs/curriculum/CURRICULUM_MAP.md` states Module 5's assessment as a
"deployment-plan + observability-instrumentation review," spanning
Chapters 11 and 12. With Chapter 12 now built, both chapters' methods
exist and this decision is evaluable for the first time, the same point
at which Chapter 10's session evaluated (and built) Module 4's own
combined assessment, and Chapter 7's session evaluated (and deferred)
Module 3's own combined assessment — see
`quality-audits/chapter-10-audit.md`'s "Module 4 combined-assessment
decision" section and `quality-audits/chapter-07-audit.md`'s "Module 3
assessment decision" section for both precedents' full reasoning.

**Decision: build a real, but deliberately partially-scoped, assessment
artifact this session — the same call Chapter 10's session made for
Module 4, not Chapter 7's deferral.** Reasoning:

1. **Is "plan + review" closer to Module 2's written-exam shape, Module
   3's deferred hands-on-build shape, or Module 4's built synthesis
   shape? Closer to Module 4's.** Module 3's deferral was specifically
   because "build-and-run an evaluation harness against a provided
   pipeline" needed a genuinely new artifact shape this repo had zero
   scaffolding for — a provided, deliberately imperfect pipeline
   fixture, a golden set, a planted regression, and an answer key. Module
   5's stated assessment, "deployment-plan + observability-instrumentation
   review," is not that shape at all — it's a design-and-computation
   review task, structurally identical to what Chapter 11's own project
   (a deployment-stage design plan, a real canary computation, a
   rollback-restorability check, an incident classification, all
   self-checked against one objectively correct answer) and this
   chapter's own project (an instrumentation-level design plan, a real
   log-completeness check, a trace-ordering check, a predictive-alert
   check, an incident classification) both already are. By the time
   Chapter 12 exists, this repo has built eight chapters' worth
   (Chapters 5-12) of exactly this `starter.py`/`solution.py`/`RUBRIC.md`
   pattern, plus Module 4's own combined version of it. A Module 5
   combined review that applies Chapter 11's and Chapter 12's own
   decision functions to one new system is a direct, well-scaffolded
   extension of a pattern proven eight times over, not a new artifact
   shape needing new tooling — the same reasoning that justified building
   Module 4's assessment rather than deferring it.
2. **A full deferral would repeat Module 3's stated reasoning without
   that reasoning's own justification actually holding here**, the same
   point Chapter 10's own session made about Module 4. Deferring anyway,
   purely because Chapter 12's own build was already a full session,
   would be a weaker, less honest deferral than Chapter 7's — this
   repo's own standing discipline is to make a real, reasoned call each
   time.
3. **A full second chapter-sized project would still be the wrong call**,
   for the same reason it was wrong for Module 4: this assessment is
   meant to test *synthesis* across two already-taught disciplines
   (deployment risk and observability risk), not re-teach either one at
   chapter depth a second time. A full second project (another
   eleven-plus fictional orgs, 8 exercises, 8 practice scenarios, a full
   project) would both duplicate work this session already did twice
   over (once for Chapter 12's own exercises/practice/project, and Module
   4's own precedent already proved this pattern once) and dilute the one
   thing a combined assessment actually needs to add: a task that
   requires reasoning across both modules at once, which neither
   Chapter 11's nor Chapter 12's own individual project tests alone.
4. **The chosen scope reflects that trade-off directly.** The built
   artifact
   (`assessments/module-assessments/module-5-deployment-plan-and-
   observability-instrumentation-review/`) reuses Chapter 11's own
   `canary_decision()` and `rollback_restorability()` and Chapter 12's
   own `predictive_alert_decision()`/`trend_slope()` functions, applied
   to one new fictional system (Faircross Multi-Region Retail Holdings/
   OpsBrief, this session's 12th and final new org), plus exactly one
   genuinely new task: `rank_review_priority()`, a real, computed
   cross-module prioritization decision (ranking a deployment problem and
   an observability problem by `monthly_incidents * severity` from real
   fixture data, producing a real, sometimes counterintuitive finding —
   the observability trend gap outranks the deployment rollback gap,
   120 to 42, because its much higher frequency outweighs the rollback's
   higher per-incident severity) — the direct Module 5 analogue of
   Module 4's own `rank_fix_priority()` task, deliberately not disguised
   as a different mechanism.
5. **Scoped intentionally smaller than a full chapter project**, matching
   Module 4's own precedent exactly: one scenario instead of eleven-plus
   fictional orgs, four parts instead of a full exercises + practice +
   project buildout, a 5-criterion/20-point rubric with the same 16/20
   passing bar as every other project and Module 4's own assessment.

Verified this session: `python3 solution.py` in the new assessment
directory passes its structural self-check 5/5, and
`python3 starter.py` (unfilled) correctly fails all 5 checks, confirming
the self-check actually discriminates a real answer from an empty
template rather than passing vacuously.
