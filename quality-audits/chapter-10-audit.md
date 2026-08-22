# Chapter 10 Quality Audit: Reliability Engineering: Retries, Fallbacks, and Circuit Breakers

Self-critique written the same session this chapter was built, following
the same honest-audit format as `quality-audits/chapter-01-audit.md`
through `quality-audits/chapter-09-audit.md`. This chapter completes
Module 4 (Production Engineering: Cost, Latency, Reliability) — not a
module boundary, so it builds directly on both Chapter 8's cost framing
and Chapter 9's latency framing rather than restarting from scratch.

## What this chapter actually teaches, and what it deliberately doesn't

Chapter 8 taught per-request cost measurement; Chapter 9 taught
time-to-first-token versus time-to-last-token. This chapter opens by
naming reliability as a third, differently-shaped axis — not a
finer-grained measurement of one request, but what a *system* does when
some of its requests fail — then stays entirely on that: the
retryable-versus-not classification (transient failures worth a second
attempt versus deterministic failures that will fail identically every
time), exponential backoff with jitter as the mitigation for why naive
immediate retries make an overloaded dependency worse, fallback design
(a secondary model, a cached/degraded response, or a clear failure
state, each with a real, disclosed trade-off, and each requiring honest
labeling so a caller can tell a fallback response from a primary one),
and circuit-breaker mechanics (the Closed/Open/Half-Open state machine
that gives many independent callers shared awareness that a dependency
is already unhealthy). It deliberately does **not** re-derive Chapter
8's or Chapter 9's arguments, even though retries have real, disclosed
cost and latency side effects (a retried call is a second billed call; a
retry sequence adds real wall-clock time) — those are named honestly in
one contained side note, not developed into a third cost or latency
chapter.

## Self-critique, honestly

- **The hook (Pikeman Freight Underwriters/BindLine) intentionally
  bundles three separate, stackable root causes** — no retryable-vs-not
  classification, no backoff, and no shared circuit breaker — rather than
  one clean single bug, mirroring Chapter 8's Kettleford hook and
  Chapter 9's TriagePath hook, both of which made the same considered
  choice. This is deliberate: real reliability incidents, like real cost
  and latency incidents, are rarely one mistake, and the lesson's
  "BindLine, Root-Caused" section names all three causes and states
  directly that no single fix alone would have closed the gap (the
  retry-storm-amplification mechanism and the forty-independent-sessions
  mechanism are genuinely different problems).
- **The incident's specific numbers (15% of calls affected, ~40
  concurrent sessions, "well over forty minutes" of visible impact
  against an "about eight minutes" real provider-side issue) are
  illustrative fixture numbers for a fictional scenario, not a captured
  real incident or a benchmark measurement** — disclosed here directly,
  the same fixture-data pattern every prior chapter's hook has used
  (Kettleford's cost multiplier, TriagePath's 8-to-12-second wait). What
  *is* real and separately, clearly labeled in this chapter is the live
  Ollama failure-inducing test below.
- **This chapter's live Ollama test deliberately differed in kind from
  every prior chapter's, per the build brief's own suggestion, and the
  result was genuinely useful, not just different for its own sake.**
  The two deterministic failures (invalid model name: HTTP 404 in
  0.014s; malformed request body: HTTP 400 in under 0.001s) were fast
  and predictable, exactly the not-retryable shape Section 3 argues for.
  The one transient-shaped case (a valid request against a model that
  needed to reload) was genuinely variable across this session — timing
  out at 0.05s, 0.5s, 15s, and a full 90s attempt, before a separate,
  later attempt succeeded at 74.061s (confirmed by `load_duration` to be
  almost entirely a cold reload), with an immediate follow-up warm call
  completing in 1.988s. This is disclosed as exactly what it is: this
  session's real experience with a locally-hosted model's own
  reliability, not smoothed into a single flattering number. It also
  directly demonstrates the chapter's own central point — a short,
  fixed timeout cannot distinguish "genuinely hung" from
  "slow-but-working" on a single call, which is precisely why retry/
  backoff and a pattern-based circuit breaker both exist.
- **The three core code examples (retry-with-backoff, fallback selection,
  circuit-breaker state machine) were each written as a small, real,
  dependency-free Python module and exercised with multiple real test
  cases before being written into the lesson** — not written to look
  plausible and left untested. Specifics disclosed in the lesson itself:
  the backoff function's real measured gaps (0.050s, 0.100s, 0.201s,
  jitter disabled for a clean comparison) actually double as claimed; the
  circuit breaker's four real test scenarios (trips on the 3rd
  consecutive failure at threshold 3, rejects a 4th call with a
  zero-invocation counter confirming no call reached the wrapped
  function, recovers to Closed after a real elapsed cooldown plus a
  successful Half-Open trial, and correctly reverts to Open rather than
  Closed when a Half-Open trial itself fails) all passed as described.
- **Both major cloud vendors' and both major model providers' own
  documentation were cited directly and paired for vendor-neutrality,
  extending Chapters 5-9's discipline**: Anthropic's and OpenAI's error
  docs for the retryable-vs-not classification; Google Cloud's retry
  strategy doc and Google's own SRE book (a canonical engineering text,
  not a single vendor's product doc) for backoff-with-jitter and the
  retry-storm mechanism; and Martin Fowler's original, vendor-independent
  circuit-breaker description paired with Microsoft's Azure Architecture
  Center reference implementation for the state-machine mechanics — one
  canonical description plus one current vendor implementation, rather
  than presenting either alone as the general pattern.
- **The exercises, practice bank, and project use a self-contained
  arithmetic-and-classification layer**
  (`exponential_backoff_delay()`, `is_retryable()`,
  `circuit_should_trip()`, `decide_fallback()`) rather than requiring a
  live model call as a runtime dependency, matching Chapters 8 and 9's
  own pattern — `python3 starter.py` runs with the Python standard
  library only, no live server or network access required, even though
  this chapter's own lesson-level code (the retry/fallback/circuit-
  breaker examples) and the live Ollama disclosure both make real calls
  where that mattered.
- **The project's grading is necessarily structural plus
  objectively-checkable architecture facts** (treatment-type assignment,
  backoff/circuit-breaker arithmetic, the fallback decision, the
  circuit-breaker-investment boolean, incident classification), not
  fully semantic — for the same reason every prior chapter's project was.
  The reasoning fields in Parts 1 and 4 are intentionally open-ended, so
  `starter.py`'s self-check verifies completeness and the facts with one
  correct answer, not prose quality. `RUBRIC.md` requires human (or
  self-) judgment for that.
- **A real drafting error was caught and fixed during this session's own
  validation pass, disclosed rather than silently corrected**: an early
  draft of the Module 4 combined assessment's `RUBRIC.md` (see below)
  asserted the wrong expected value for `reliability_fallback_decision`
  (`"cached_response"` instead of the actual, correctly-computed
  `"clear_failure"` — the 25-minute-old cache is past the 20-minute
  staleness tolerance in the fixture as written) while the code itself
  was already correct and self-consistent (the structural check compares
  against a dynamically-computed expected value, not a hardcoded
  string). The narrative text was corrected to match the real computed
  output before this session ended, the same "verify, don't assume"
  discipline this course applies everywhere else, applied here to its
  own newly-written rubric prose.

## Fictional-org exclusion check, done explicitly

Checked against every org already used in this repo (Chapters 1-9) and
`ai-security-for-everyone`'s own exclusion list (per
`quality-audits/chapter-09-audit.md`), extending rather than restarting
the running check:

- **Already used in this repo (Chapters 1-9)**: Northfield Logistics/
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
  EMS Network/DispatchAssist.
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
  and confirmed clean (grepped directly, case-insensitively, against
  `chapter-09-audit.md`'s text for every candidate root before use, zero
  matches for every one)**: Pikeman Freight Underwriters/BindLine
  (lesson); Loxley Community Bank/LedgerAssist (exercises); Wetherby
  Textile Mills, Farleigh Orchards, Duncliffe Media Group, Crowmarsh
  Analytics, Stonecrop Veterinary Labs, Halcombe Ferry Lines, Wickmoor
  Underwriters, Barrowfield Machine Works (practice bank, 8 orgs);
  Corrigan Steelworks/LineWatch (project); Pellham Shipping/RouteBrief
  (Module 4 combined assessment, built this session — see below).
  Deliberately favored fully distinct, unused-elsewhere roots
  ("Pikeman," "Loxley," "Wetherby," "Farleigh," "Duncliffe," "Crowmarsh,"
  "Stonecrop," "Halcombe," "Wickmoor," "Barrowfield," "Corrigan,"
  "Pellham") over any name sharing a root with an existing org from
  either list.

**12 new fictional orgs used this session** — the full list above, for
the next session's exclusion check to extend rather than restart.

## Source verification, done honestly

Every external source cited in `lesson.html` was fetched and read live
this session, on **2026-08-22**, none reused from a prior chapter's
citation set without re-verifying:

| # | Source | Verified live this session |
|---|--------|------------------------------|
| 1 | Anthropic, Claude API errors | Fetched and read live, clean. Direct source for the retryable-classification argument (5xx retried with backoff, SDKs auto-retry transient failures), Anthropic's implementation. |
| 2 | OpenAI, Error codes | Fetched and read live, clean (redirect from `platform.openai.com/docs/guides/error-codes` to `developers.openai.com/api/docs/guides/error-codes`, followed and re-fetched at the new host). Direct source for the not-retryable argument (billing/quota errors need the underlying issue fixed, not a retry), OpenAI's implementation, cited alongside Anthropic's for vendor-neutrality. |
| 3 | Google, Site Reliability Engineering — "Addressing Cascading Failures" | Fetched and read live, clean. Direct, worked-example source for why immediate retries compound an overloaded backend's own load (the 100 QPS to 200 QPS to 300 QPS retry-amplification example) — the central argument of the backoff section. |
| 4 | Google Cloud, Retry strategy (Cloud Storage) | Fetched and read live, clean. Direct source for the exponential-backoff-with-jitter definition and why immediate/short-delay retries risk cascading failures. |
| 5 | Martin Fowler, CircuitBreaker | Fetched and read live, clean. Direct, original-pattern source for the circuit breaker's purpose (many callers on an unresponsive supplier risking cascading resource exhaustion) and core mechanism (trip after a threshold, reject immediately without calling the protected function). |
| 6 | Microsoft, Circuit Breaker pattern (Azure Architecture Center) | Fetched and read live, clean. Direct source for the full Closed/Open/Half-Open state-machine mechanics, including the Half-Open state's own purpose (preventing a recovering service from being flooded), cited alongside Fowler's original description for vendor-neutrality. |

All 6 sources returned clean, readable, on-topic live content this
session. Two attempted fetches were abandoned before landing on cleaner
alternatives, disclosed rather than silently dropped: an initial attempt
at AWS's "Timeouts, Retries, and Backoff with Jitter" article
(`aws.amazon.com/builders-library/...`, redirecting to
`builder.aws.com/content/...`) returned only page-shell metadata with no
readable body content on fetch (a JS-rendered page the fetch tool
couldn't extract text from), replaced with Google's SRE book chapter,
which covers the same retry-amplification mechanism with a fully
readable, quotable worked example. A search-suggested route through
`platform.openai.com/docs/guides/error-codes` triggered an automatic
301 redirect to `developers.openai.com/api/docs/guides/error-codes`,
followed and re-verified at the redirected URL rather than assumed
equivalent.

## Live-model-testing disclosure

Re-checked fresh this session: `curl -m 10
http://localhost:11434/api/tags` responded normally, confirming the
installed model (`llama3.2:latest`). Per this chapter's own subject and
the build brief's suggestion, this session ran a different kind of live
test than Chapters 1-9 used: instead of timing a successful call, this
session deliberately induced real failures and disclosed the actual
error shape:

- **Invalid model name** (`"model": "definitely-not-a-real-model:latest"`)
  &rarr; real HTTP **404** in **0.014s**, body
  `{"error":"model 'definitely-not-a-real-model:latest' not found"}`.
- **Malformed request body** (`"messages"` sent as a string instead of a
  list) &rarr; real HTTP **400** in under **0.001s**, body
  `{"error":"json: cannot unmarshal string into Go struct field
  ChatRequest.messages of type []api.Message"}`.
- **A well-formed, valid request** was attempted at four different
  timeout budgets across two separate processes this session: 0.05s
  (timed out, as expected at that budget), 0.5s (timed out), 15s (timed
  out), and a full 90s attempt (also timed out) — then, in a separate,
  later process, a fresh attempt succeeded after **74.061 seconds**,
  with the response's own `load_duration` field showing **70.958
  seconds** of that as model-load time (the model had apparently been
  unloaded from memory between attempts). An immediate follow-up call,
  with the model now warm, completed in **1.988 seconds**.

This variability is disclosed honestly rather than smoothed into one
number: the two deterministic failures were fast and completely
predictable every time, exactly the not-retryable shape this chapter
argues for; the one transient-shaped case was genuinely unpredictable at
any single fixed timeout within this session, directly illustrating why
a fixed timeout alone can't distinguish "hung" from "slow-but-working,"
and why this chapter's own retry/backoff and pattern-based
circuit-breaker tools exist for exactly that ambiguity. This continues
rather than repeats Chapter 9's finding (a real cold-start of 57.195s
followed by warm calls under 1.2s) — this session's own cold-start
(74.061s) landed in a similar range but was reached only after several
shorter-timeout attempts genuinely failed first, not on the first try,
and is reported as such.

The exercises/practice/project's own classification-and-arithmetic
functions (`is_retryable()`, `exponential_backoff_delay()`,
`circuit_should_trip()`, `decide_fallback()`) were executed for real
this session and their solution files verified to score perfectly
(exercises: 17/17; practice: 8/8; project: 10/10 structural checks), and
the lesson's own three code examples (retry-with-backoff, fallback
selection, circuit-breaker state machine) were separately run against
multiple real test scenarios each, described in full in the lesson text
and in the self-critique above.

## Module 4 combined-assessment decision

`docs/curriculum/CURRICULUM_MAP.md` states Module 4's assessment as "an
applied cost/latency/reliability engineering exercise," spanning
Chapters 8, 9, and 10. With Chapter 10 now built, all three chapters'
methods exist and this decision is evaluable for the first time, the
same point at which Chapter 7's session evaluated (and deferred) Module
3's own combined assessment — see `quality-audits/chapter-07-audit.md`'s
"Module 3 assessment decision" section for that precedent's full
reasoning.

**Decision: build a real, but deliberately partially-scoped, assessment
artifact this session — not a full deferral, and not a full second
chapter project.** Reasoning:

1. **The precedent that justified Module 3's deferral does not transfer
   cleanly to Module 4.** Chapter 7's session deferred Module 3's
   assessment specifically because "build-and-run an evaluation harness
   against a provided pipeline" needed a genuinely new artifact shape
   this repo had zero scaffolding for at the time — a provided,
   deliberately imperfect pipeline fixture, a golden set, a planted
   regression, and an answer key checking whether a learner's assembled
   harness caught it. Module 4's stated assessment — "an applied
   cost/latency/reliability engineering exercise" — is not that shape.
   By the time Chapter 10 exists, this repo has built three chapters'
   worth of real, working `starter.py`/`solution.py`/`RUBRIC.md`
   projects (Chapter 8's cost project, Chapter 9's latency project,
   Chapter 10's own reliability project), each following the exact same
   pattern: a fictional system, a set of real decision functions, a
   structural self-check, and a self-graded rubric. A combined Module 4
   exercise that applies all three chapters' own decision functions to
   one system is a direct, well-scaffolded extension of a pattern this
   repo has now proven three times over, not a new artifact shape
   needing new tooling.
2. **Given that the shape isn't new, a full deferral would repeat Module
   3's stated reasoning without that reasoning's own justification
   actually holding.** Deferring anyway, purely because Chapter 10's own
   build was already a full session, would be a weaker, less honest
   deferral than Chapter 7's — this repo's own standing discipline is to
   make a real, reasoned call each time, not to treat "defer" as a
   default outcome once established once.
3. **A full second chapter-sized project would still be the wrong
   call**, though, for a real reason: Module 4's assessment is meant to
   test *synthesis* across three already-taught disciplines, not
   re-teach any of them at chapter depth a second time. Building a full
   second project (eleven more fictional orgs, 8 exercises, 8 practice
   scenarios, a full project) would both duplicate work this session
   already did three times over inside Chapter 10 itself and risk
   diluting the one thing a combined assessment actually needs to add:
   a task that requires reasoning across all three axes at once, which
   none of Chapters 8, 9, or 10's own individual projects tests alone.
4. **The chosen scope reflects that trade-off directly.** The built
   artifact (`assessments/module-assessments/module-4-cost-latency-
   reliability-engineering-exercise/`) reuses Chapter 8's, 9's, and
   10's own real decision functions (`should_use_cache()`,
   `decide_streaming()`, `decide_fallback()`, `circuit_should_trip()`)
   applied to one new fictional system (Pellham Shipping/RouteBrief,
   the session's 12th and final new org), plus exactly one genuinely new
   task: `rank_fix_priority()`, a real, computed cross-axis
   prioritization decision (ranking three real problems — one per axis
   — by `monthly_incidents * severity` from fixture data, producing a
   non-obvious result where the highest-frequency, moderate-severity
   problem outranks the lowest-frequency, highest-severity one) that
   forces genuine reasoning across all three chapters at once rather
   than three separate chapter recaps. It is one scenario and four
   parts, not eleven orgs and 24 hands-on tasks — real, tested (the
   solution scores 6/6 on its own structural self-check), gradeable
   (`RUBRIC.md`, 20 points, 16 passing), and honestly scoped smaller
   than a chapter, documented as such in its own `README.md`.
5. **Site-navigation scope was deliberately left out.** This artifact is
   not wired into `assets/chapters-data.js`'s `examPath` field, since
   that field's own documented convention (see the comment at the top of
   `chapters-data.js`) is specifically for a module's *written exam* in
   `assessments/written-exams/`, and this is a hands-on applied exercise,
   a different shape — mislabeling it as a written exam would be its own
   small honesty failure. It is registered here, in this audit, and in
   `PROJECT_STATE.md`, where a future session (or a human reviewer) can
   find it.

This is a real, working, honestly-scoped decision — not "build
everything" and not "defer again by default." The next module boundary
this reasoning should inform: Module 5's own assessment
("deployment-plan + observability-instrumentation review," per
`CURRICULUM_MAP.md`) is evaluable once Chapters 11 and 12 both exist,
and whichever session reaches that point should make its own honest
call the same way, rather than mechanically repeating either this
session's or Chapter 7's decision.

## Local validation run this session

```
bash scripts/local_check.sh
```

All 6 checks passed: required folders present; no placeholder text;
Python syntax clean across all `chapters/**/*.py` files; every
`exercises/solution.py`, `practice/solution.py`, and `project/
solution.py` under `chapters/` (including Chapter 10's own three) ran
without error; JS syntax clean and every chapter `path`/module
`examPath` in `assets/chapters-data.js` resolves to a real file
(including Chapter 10's newly-added `path`); no likely secrets found.
The Module 4 combined assessment's own `solution.py` (outside
`chapters/`, in `assessments/module-assessments/`) was run and verified
separately, since `scripts/local_check.sh`'s solution-file scan is
scoped to `chapters/*/{exercises,practice,project}/solution.py` — see
the "Live-model-testing disclosure" section above for its 6/6 result.

## Registration and site-staleness check, done before adding Chapter 10

Per this course's own standing discipline (three prior sessions have
each found and fixed a real staleness gap this way), Chapter 9's
registration and the site's chapter/module counts were checked before
adding Chapter 10's own:

- **`assets/chapters-data.js`**: Chapter 9's entry already had a correct
  `path` (confirmed, no fix needed this session — the second consecutive
  chapter to find its predecessor's registration already correct,
  following Chapters 8 and 9's own sessions). Chapter 10's own entry
  existed as a placeholder with no `path` (expected, since it hadn't
  shipped yet) and was given one this session.
- **`index.html`**: hero stats read "9 of 13 chapters live" / "3 of 6
  modules complete" and the "All Chapters" intro paragraph still said
  "Chapters 1-9 are live... Chapters 10-13 are scoped... and
  scaffolded" — both were current for the state before this session and
  updated to "10 of 13" / "4 of 6" and "Chapters 1-10 are live...
  Chapters 11-13 are scoped" as part of this session's own registration
  work, not a pre-existing staleness bug.
- **`docs/curriculum/index.html`**: a **real, pre-existing staleness gap
  was found and fixed this session** — the Chapter 9 chapter-card was
  already correctly marked "Live" with a working link, but the page's
  own `<p class="lede">` summary paragraph below the chapter grid still
  read "Chapters 1-8 are live end to end... Module 4... has started with
  Chapter 8's cost engineering," not yet updated for Chapter 9's own
  shipment. This is the same *category* of gap Chapter 7's session found
  in `index.html`'s hero stats (a summary paragraph, not the individual
  chapter cards, going stale) — found here in the roadmap page's
  intro text as a genuinely different, previously-unfixed location.
  Fixed alongside Chapter 10's own registration: the paragraph now
  reads "Chapters 1-10 are live end to end... Module 4... [is] all
  complete," and Chapter 10's own chapter-card was updated from "Chapter
  10 — Soon" (no link) to "Chapter 10 — Live" with a working link.
- **`README.md`**: a **second real, pre-existing staleness gap was
  found and fixed this session** — the "Current status" section still
  read "Chapter 1... is live. Chapters 2-13 are scoped... but not yet
  built," unchanged since before Module 1 was even completed, despite
  Chapters 1-9 having shipped since. This is the first session in this
  repo's history to check `README.md`'s own status section against
  reality rather than assuming only `index.html` and
  `docs/curriculum/index.html` needed the check — worth flagging for
  future sessions specifically: check `README.md` too, every time, not
  just the two HTML entry points.

This confirms the handoff brief's own point directly: two clean results
in a row (Chapters 8 and 9's sessions each found their predecessor's
`chapters-data.js` registration already correct) is not proof a later
session's gap can't exist elsewhere — this session found zero gaps in
`chapters-data.js` but two real, previously-undetected gaps in the two
prose-summary locations (`docs/curriculum/index.html`'s lede paragraph,
`README.md`'s status section), neither of which any prior session's
audit had flagged as checked.
