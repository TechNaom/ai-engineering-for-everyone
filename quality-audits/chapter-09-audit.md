# Chapter 9 Quality Audit: Latency Engineering: Streaming, Batching, and Parallelism

Self-critique written the same session this chapter was built, following
the same honest-audit format as `quality-audits/chapter-01-audit.md`
through `quality-audits/chapter-08-audit.md`. This chapter continues
Module 4 (Production Engineering: Cost, Latency, Reliability) — not a
module boundary, so it builds directly on Chapter 8's cost-vs-latency
framing rather than restarting from scratch.

## What this chapter actually teaches, and what it deliberately doesn't

Chapter 8 taught the three levers behind an out-of-control bill: token
waste, caching, and model routing — all about cost. This chapter opens by
naming cost and latency as separate, independently measurable failure
axes, then stays entirely on the latency one: time-to-first-token versus
time-to-last-token as two genuinely different numbers, what streaming
does (perceived responsiveness) and does not do (total generation time),
the real throughput-versus-individual-wait trade-off in batching (both
the explicit asynchronous-batch-API kind and the invisible serving-layer
kind), and where a pipeline's own real data dependencies cap how much
parallelism can help, regardless of available compute. It deliberately
does **not** re-derive Chapter 8's cost argument, even though streaming,
batching, and parallelism each have real cost side effects — those are
named honestly in one contained note each, not developed into a second
cost chapter. It does not cover reliability (retries, fallbacks, circuit
breakers — Chapter 10's scope) and does not attempt Module 4's own
combined assessment, which spans all three chapters and remains a
Chapter 10 (or later) decision per this session's build brief.

## Self-critique, honestly

- **This chapter got a real, live-measured time-to-first-token from
  Ollama, unlike every prior chapter in this course** — worth stating
  plainly rather than downplaying, since the handoff brief specifically
  flagged this as the most convincing kind of evidence this subject could
  produce. The genuine cold-start result (57.195 seconds to first token,
  almost entirely model-load time) is disclosed alongside the flattering
  warm-call numbers (0.516s-1.166s TTFT) rather than only reporting the
  clean warm numbers — an honest asymmetry would have been reporting only
  the fast calls and treating the 57-second one as a fluke to discard.
  It isn't a fluke; it's the real cost of a cold local model, and it's a
  genuine, if incidental, latency-engineering lesson in its own right
  (keeping a model warm matters).
- **The single-session Ollama benchmark is real but small-sample.** Three
  warm TTFT measurements and one parallel-vs-serial comparison (three
  concurrent calls against one local model instance) are enough to
  demonstrate the TTFT-flat/TTLT-scales pattern and the
  real-but-bounded-by-backend-capacity parallelism pattern clearly, but
  they are not a rigorous statistical benchmark — no repeated trials, no
  variance reported, one specific model (`llama3.2:latest`) on one
  specific local machine. The lesson states the exact numbers measured
  rather than implying a broader claim about "typical" LLM latency
  behavior across models or hardware.
- **The parallel-vs-serial benchmark's result (2.863s serial vs. 2.593s
  parallel, a real but modest 10% gain) is disclosed honestly rather than
  reported as a dramatic speedup.** A single local Ollama instance has
  limited spare compute capacity, so the gain is real but small — exactly
  the "capped by real backend capacity" point the lesson makes, and a
  more honest, more pedagogically useful result than an inflated claim
  would have been. Individual call latencies actually got *worse* under
  concurrency (1.963s-2.589s vs. 0.893s-1.050s serial), which the lesson
  states directly rather than omitting because it complicates a clean
  "parallelism wins" narrative.
- **The hook's TriagePath incident intentionally bundles two distinct
  root causes** (a genuinely sequential pipeline that parallelism cannot
  fix, and a missing streaming layer that does fix the perceived-
  responsiveness half of the complaint) rather than one clean single
  cause. This mirrors Chapter 8's own considered choice to bundle three
  compounding causes into Kettleford's hook rather than presenting a
  single "gotcha" bug — real latency incidents, like real cost incidents,
  are rarely one mistake, and the lesson names both causes and both
  fixes explicitly rather than collapsing them into one story beat.
- **The batching section's central citation (source 4, DigitalOcean's
  "LLM Inference Trilemma") is doing more argumentative work than any
  single source in this chapter** — it's the direct source for the core
  batching-latency trade-off argument, not just a supporting statistic.
  This is disclosed rather than masked; the section also cites both
  Anthropic's and OpenAI's own batch-API documentation directly (sources
  3 and 5) so the asynchronous-batch-API half of the argument doesn't
  depend on the DigitalOcean source alone.
- **The exercises, practice bank, and project use a self-contained
  arithmetic layer (`sequential_latency()`, `parallel_latency()`,
  `classify_perceived_latency()`, `batch_added_wait()`, `decide_
  streaming()`) rather than requiring a live model call as a runtime
  dependency.** The lesson's own live-tested code makes real HTTP calls
  to a local Ollama endpoint and discloses that choice directly; the
  hands-on artifacts instead operate on fixed, pre-stated timing values
  so `python3 starter.py` runs with the Python standard library only, no
  live server or network access required — the same fixture-based-
  arithmetic pattern Chapter 8's exercises used for its cost arithmetic.
- **The project's grading is necessarily structural plus objectively-
  checkable architecture facts** (fix-type assignment, latency
  computation, streaming decision, the parallelism-investment boolean,
  incident classification), not fully semantic — for the same reason
  every prior chapter's project was. The reasoning fields in Parts 1 and
  4 are intentionally open-ended, so `starter.py`'s self-check verifies
  completeness and the facts with one correct answer, not prose quality.
  `RUBRIC.md` requires human (or self-) judgment for that.
- **The lesson's cost side-notes (streaming has no independent cost
  effect; batching and parallelism both interact with spend) are
  deliberately brief** — one contained paragraph each, not developed
  arguments — precisely to avoid the "cost engineering, part 2" trap this
  session's build brief named explicitly. A reader who wants the full
  cost argument is pointed back to Chapter 8, not given a second, weaker
  version of it here.

## Fictional-org exclusion check, done explicitly

Checked against every org already used in this repo (Chapters 1-8) and
`ai-security-for-everyone`'s own exclusion list (per
`quality-audits/chapter-08-audit.md`), extending rather than restarting
the running check:

- **Already used in this repo (Chapters 1-8)**: Northfield Logistics/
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
  Network/PanelBrief.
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
  and confirmed clean (grepped directly against `chapter-08-audit.md`'s
  text, zero matches for every candidate root)**: Verdigris Health
  Systems/TriagePath (lesson); Ondermoor Freight Exchange/LoadCast
  (exercises); Nightjar Community Radio, Quillstone Architecture Studio,
  Basilwood Drone Surveys, Larchmoor Craft Brewery, Vulpine Wildlife
  Sanctuary, Innisfree Boatyard, Halloway Waterworks Cooperative,
  Tanglewild Dry Cleaners (practice bank, 8 orgs); Girandole Regional EMS
  Network/DispatchAssist (project). Deliberately favored fully distinct,
  unused-elsewhere roots ("Verdigris," "Ondermoor," "Nightjar,"
  "Quillstone," "Basilwood," "Larchmoor," "Vulpine," "Innisfree,"
  "Halloway," "Tanglewild," "Girandole") over any name sharing a root
  with an existing org from either list, verified with a direct
  case-insensitive grep of each candidate name against
  `chapter-08-audit.md` before use — every one returned zero matches.

**11 new fictional orgs used this session** — the full list above, for
the next session's exclusion check to extend rather than restart.

## Source verification, done honestly

Every external source cited in `lesson.html` was fetched and read live
this session, on **2026-08-22**, none reused from a prior chapter's
citation set without re-verifying:

| # | Source | Verified live this session |
|---|--------|------------------------------|
| 1 | Anthropic, Streaming Messages | Fetched and read live, clean. Direct source for `"stream": true` and server-sent-events mechanism, Anthropic's implementation. |
| 2 | OpenAI, Streaming responses | Fetched and read live, clean. Direct source for streaming's stated purpose ("start printing or processing the beginning of the model's output while it continues generating"), OpenAI's implementation, cited alongside Anthropic's for vendor-neutrality. |
| 3 | Anthropic, Batch processing (Message Batches API) | Fetched and read live, clean. Direct source for the asynchronous-batch-API turnaround/discount figures, Anthropic's implementation. |
| 4 | DigitalOcean, "The LLM Inference Trilemma: Throughput, Latency, Cost" | Fetched and read live, clean. Direct source for the serving-layer batching latency-throughput trade-off — the central argument of the batching section, doing the most argumentative work of any single source in this chapter (flagged in the self-critique above). |
| 5 | OpenAI, Batch API | Fetched and read live, clean. Direct source for the asynchronous-batch-API turnaround/discount figures, OpenAI's implementation, cited alongside Anthropic's for vendor-neutrality. |
| 6 | Nielsen Norman Group, "Response Times: The 3 Important Limits" | Fetched and read live, clean. Direct source for the classic 0.1s/1s/10s perceived-responsiveness thresholds, applied to TriagePath's own wait. |
| 7 | Zylos Research, "Speculative Execution and Parallel Tool Calling" | Fetched and read live, clean. Direct source for the parallelism-safety/data-dependency framing, applied to TriagePath's own extract-classify-draft chain. |

All 7 sources returned clean, readable, on-topic live content this
session. One additional URL was attempted and abandoned before the
current source 7 was found, disclosed rather than silently dropped:
`hackernoon.com/the-compounding-latency-crisis-of-multi-step-ai-workflows`
(found via web search, thematically the best match for the
parallelism-dependency argument) returned an HTTP 403 bot-protection
gate on fetch and was replaced with the Zylos Research source, which
covers the same dependency-safety argument and was independently
verified live.

## Live-model-testing disclosure

Re-checked fresh this session: `curl -m 10
http://localhost:11434/api/tags` responded normally, confirming the
installed model (`llama3.2:latest`). Unlike every prior chapter in this
course (all of which independently found `/api/chat` hanging past an
18-second timeout), this session made a genuine, generous-timeout attempt
at a real streaming `POST /api/chat` call — and it succeeded. This is the
first chapter in this repo to get a real, live-measured model response
from Ollama's chat endpoint.

Because latency was this chapter's actual subject, both the cold-start
and warm results are disclosed, not just the flattering one. The very
first call (model not yet loaded into memory) took 57.195 seconds to
produce its first token — confirmed by the response's own
`load_duration` field to be almost entirely model-load time, not
generation time. Every subsequent warm call produced a first token in
under 1.2 seconds regardless of eventual response length (0.516s, 0.693s,
1.166s across three different prompts), while time-to-last-token scaled
directly with how much the model had to generate (0.718s for 3 output
tokens, 1.419s for 8, 20.306s for 175) — the exact TTFT-flat/TTLT-scales
pattern Sections 3, 4, and 6 of the lesson are built around, measured
directly rather than asserted. A separate serial-versus-parallel
benchmark (three independent one-line prompts) measured 2.863s serial
versus 2.593s parallel wall-clock time, with individual call latencies
increasing under concurrent load (1.963s-2.589s versus 0.893s-1.050s
serial) — a real, modest gain bounded by the single local backend's real,
finite capacity, disclosed honestly rather than reported as a larger win
than actually occurred.

The exercises/practice/project's own arithmetic functions
(`sequential_latency()`, `parallel_latency()`,
`classify_perceived_latency()`, `batch_added_wait()`,
`decide_streaming()`) were executed for real this session and their
solution files verified to score perfectly (exercises: 17/17; practice:
8/8; project: 10/10 structural checks), operating on fixed, disclosed
timing fixtures rather than requiring a live server connection to run.

## Honest gaps and limitations

- **The latency numbers throughout this chapter are real measurements
  from one local model on one local machine, not a captured production
  trace or a claim about typical hosted-provider latency.** TriagePath's,
  LoadCast's, and DispatchAssist's specific per-step timings are
  illustrative fixtures, disclosed as exactly that, consistent with every
  prior chapter's fixture-data pattern — the Ollama benchmark numbers are
  real and separately, clearly labeled as their own thing.
- **This chapter does not build a latency-regression gate**, despite the
  method section's "re-measure after each change" step naming the same
  baseline-comparison discipline Chapter 7 established for quality and
  Chapter 8 suggested for cost. That remains a named, not built,
  forward-pointer, the same restraint prior chapters used for concepts
  adjacent to but outside their own scope.
- **Module 4's own combined assessment ("applied cost/latency/
  reliability engineering exercise") was not evaluated or built this
  session**, per the explicit instruction that this decision belongs to
  Chapter 10 (or later), once all three of Module 4's chapters exist —
  the same discipline Module 3's assessment decision followed, evaluated
  only once Chapters 5-7 all existed.
- **Chapter 8's own registration entry in `assets/chapters-data.js`,
  `docs/curriculum/index.html`, and `index.html`'s hero-stats/intro copy
  was re-verified this session before Chapter 9's own entry was added**,
  per this chapter's build brief. Chapter 8's entry was confirmed already
  correct and "Live" with a working `path`; `index.html`'s hero stats
  ("8 of 13 chapters live," "3 of 6 modules complete") and intro
  paragraph ("Chapters 1-8 are live end to end") were confirmed current
  for their pre-Chapter-9 state — no staleness was found needing a fix
  beyond this session's own additions. `README.md` was checked and found
  to contain no chapter/module count references at all, so nothing there
  needed updating. This session's own additions (Chapter 9's `path` in
  `chapters-data.js`, the hero-stats and intro-copy bump to "9 of 13,"
  and the roadmap page's Chapter 9 card flipped from "Soon" to "Live"
  with a working `href`) were added following the same pattern Chapter
  8's session used.
