# Chapter 11 Quality Audit: Deployment Patterns for LLM Applications

Self-critique written the same session this chapter was built, following
the same honest-audit format as `quality-audits/chapter-01-audit.md`
through `quality-audits/chapter-10-audit.md`. This chapter **starts
Module 5 (Shipping and Operating LLM Systems)** — a genuine module
boundary, similar in shape to the Chapter 7-to-8 transition, not a
continuation of Module 4 (Chapters 8-10, Production Engineering: Cost,
Latency, Reliability).

## What this chapter actually teaches, and what it deliberately doesn't

Module 4 taught a feature's steady-state behavior: cost per request
(Chapter 8), time-to-first-token/time-to-last-token (Chapter 9), and what
a system does when a request fails (Chapter 10). This chapter opens by
naming a genuinely different subject: how a *change* to a feature —
a new prompt, a new model version, a new threshold — reaches production
without the moment of change itself becoming the incident. It stays
specifically on deployment mechanics: shadow deployment (observing a
candidate against real traffic with output discarded), canary rollout
(a real, stated promotion/rollback decision rule — not "watch it and
see"), rollback design (a real, pre-declared trigger, rollback speed, and
what state actually restores versus what a rollback can never undo), and
config-vs-code separation (why a prompt/threshold/routing-weight change
should be deployable independently of code, and what that operationally
buys). It deliberately does **not** rebuild Chapter 7's regression-
testing argument (catching a bad change before it ships, in CI) or
Chapter 10's reliability argument (containing a dependency failure a team
doesn't control) under a new name — both are named honestly, in one
contained side note in Section 2, as adjacent-but-distinct, with one
explicit, legitimate connection kept (a canary that rolls back on a
Chapter-10-style reliability signal) rather than either being silently
re-derived.

## Self-critique, honestly

- **The hook (Hartwell Sports Media/RecapCast) is a genuinely
  deployment-shaped incident, distinct from Chapters 1-10's own hooks**:
  no shadow or canary stage of any kind (the change went from "an
  engineer edited a file" to "every regional broadcast feed" in one
  step), plus a real rollback-design gap (the routing config that
  decided which template ID fed which region had been consolidated into
  the same file as the prompt template six months earlier, so reverting
  the template alone didn't restore the routing state that had also
  changed), plus the honest, distinct point that a rollback can never
  un-show a live broadcast — output a viewer already saw isn't something
  any revert restores. This is a different failure shape from Chapter
  10's own hook (a retry storm compounding an already-failing dependency
  the team didn't control) — RecapCast's incident is entirely about a
  change the team itself made and fully controlled, with every request
  it served that day otherwise succeeding.
- **The incident's specific numbers (twelve minutes to notice, six more
  to reconstruct routing, eighteen minutes total) are illustrative
  fixture numbers for a fictional scenario, not a captured real incident
  or a benchmark measurement** — disclosed here directly, the same
  fixture-data pattern every prior chapter's hook has used (Pikeman's
  ~40 concurrent sessions, Verdigris's 8-12 second wait). What *is* real
  and separately, clearly labeled is the live Ollama-measured canary
  simulation below.
- **This chapter's live Ollama test deliberately differed in kind from
  every prior chapter's, honestly scoped to its own subject.** The
  handoff brief itself flagged that this chapter's subject (routing and
  decision logic around a change) doesn't fit a live test as directly as
  Chapters 9's and 10's own subjects (raw call timing, induced failure
  shapes) did — and rather than forcing an artificial fit, this session
  found a genuine one: simulating Section 4's canary promote/rollback
  decision against real measured latency numbers from actual live
  calls, disclosed with its real limitation (only one local model
  available, so two differently-configured request slices — not a true
  two-version A/B — stood in for a canary's two traffic populations).
  The real result (a genuine ~2.1x latency increase, `canary_decision()`
  correctly returning `"hold"` because n=5 real calls per slice is too
  small a sample to trust) is a genuinely useful finding, not a
  contrived one: it demonstrates the sample-size gate's own purpose
  against real numbers instead of asserting it in the abstract.
- **All four core code examples (`shadow_compare()`,
  `canary_decision()`, `rollback_should_trigger()`,
  `is_config_deployable()`) were written as small, real, dependency-free
  Python functions and exercised against multiple real test cases before
  being written into the lesson** — not written to look plausible and
  left untested. Specifics disclosed in the lesson itself: `shadow_compare()`
  tested against agreement, silent disagreement, and a shadow-path crash
  (3/3); `canary_decision()` tested against an under-powered sample, a
  clean promote, an error-rate rollback, a latency rollback, and a
  borderline hold (5/5); `rollback_should_trigger()` tested against a
  clear spike, an insufficient spike, an at-threshold case, and a manual
  override (4/4); `is_config_deployable()` tested against two config-shaped
  and two code-shaped changes (4/4). The exercises/practice/project's own
  versions of these same functions were separately run to verify
  perfect/passing scores (below).
- **Vendor-neutrality discipline was applied deliberately, given how
  strong and well-documented the vendor material in this specific space
  is.** Six sources were cited across four independent origins: Martin
  Fowler's original, vendor-independent canary-release description; the
  CNCF's Istio project (not a single cloud vendor) for shadow/traffic-
  mirroring mechanics; both AWS CodeDeploy and Google Cloud Deploy's own
  current canary implementations (two major cloud vendors, not one); AWS
  CodeDeploy's own rollback-mechanics documentation; and LaunchDarkly's
  feature-flag framing for config-vs-code separation. No single vendor's
  tooling is presented as if it were the general pattern anywhere in the
  lesson.
- **A real limitation, disclosed rather than hidden**: this chapter's
  project (`RefillNote`) and its lesson hook (`RecapCast`) are both,
  loosely, "media/consumer-facing text generation" domains, similar in
  shape to several prior chapters' hooks. The exercises (Cobblestone
  Grocers) and practice bank deliberately diversify into grocery,
  freight, dental, airport, water-utility, library, senior-living, and
  auto-auction domains specifically to avoid every one of this chapter's
  eleven new fictional orgs clustering in one industry.

## Fictional-org exclusion check, done explicitly

Checked against every org already used in this repo (Chapters 1-10) and
`ai-security-for-everyone`'s own exclusion list (per
`quality-audits/chapter-10-audit.md`), extending rather than restarting
the running check:

- **Already used in this repo (Chapters 1-10)**: Northfield Logistics/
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
  Shipping/RouteBrief.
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
  the full combined list above for every candidate root before use, zero
  matches for every one)**: Hartwell Sports Media/RecapCast (lesson);
  Cobblestone Grocers/AisleAssist (exercises); Widmore Freight Exchange,
  Applecross Dental Group, Fintry Credit Union, Duskgrove Regional
  Airport Authority, Rutherglen Water Authority, Kellbrook Public
  Library, Winterholt Senior Living, Norwynn Auto Auction (practice
  bank, 8 orgs); Vellcross Pharmacy Network/RefillNote (project).
  Deliberately favored fully distinct, unused-elsewhere roots
  ("Hartwell," "Cobblestone," "Widmore," "Applecross," "Fintry,"
  "Duskgrove," "Rutherglen," "Kellbrook," "Winterholt," "Norwynn,"
  "Vellcross") over any name sharing a root with an existing org from
  either list, verified programmatically this session (a short script
  compiled every org name from both lists into a word set and checked
  each candidate for any substring overlap in either direction before
  it was used).

**11 new fictional orgs used this session** — the full list above, for
the next session's exclusion check to extend rather than restart.

## Source verification, done honestly

Every external source cited in `lesson.html` was fetched and read live
this session, on **2026-08-22**, none reused from a prior chapter's
citation set without re-verifying:

| # | Source | Verified live this session |
|---|--------|------------------------------|
| 1 | Istio, Traffic Mirroring | Fetched and read live, clean. Direct source for Section 3's shadow-deployment definition — mirrored requests are "fire and forget," responses "discarded," the caller never sees shadow output. |
| 2 | Google Cloud Deploy, Canary deployment strategy | Fetched and read live, clean. Direct source for Section 3's risk-reduction framing and Section 4's staged-percentage canary description (25%/50%/75%/100% phases), cited alongside AWS for vendor-neutrality. |
| 3 | Martin Fowler, CanaryRelease | Fetched and read live, clean. Direct, original-pattern source for Section 4's canary definition and rollback framing. |
| 4 | AWS, Working with deployment configurations in CodeDeploy | Fetched and read live, clean. Direct source for Section 4's concrete percentage-and-time canary example (10% first increment, remaining 90% 5-30 minutes later), cited alongside Google Cloud's for vendor-neutrality. |
| 5 | AWS, Redeploy and roll back a deployment with CodeDeploy | Fetched and read live, clean. Direct source for Section 5's rollback-trigger argument (fires "when a deployment fails or when a monitoring threshold you specify is met") and rollback mechanics ("redeploying a previously deployed revision"). |
| 6 | LaunchDarkly, Feature Flags: Deploy vs. Release | Fetched and read live, clean. Direct source for Section 6's config-vs-code separation argument and its concrete operational payoff (near-instant reversibility without a rollback/redeploy cycle). |

All 6 sources returned clean, readable, on-topic live content this
session on the first successful fetch attempt for each. Two other
candidate fetches were attempted and abandoned before landing on the six
above, disclosed rather than silently dropped: an initial attempt at an
AWS whitepaper page
(`docs.aws.amazon.com/whitepapers/latest/practicing-continuous-
integration-continuous-delivery/deployment-strategies.html`) returned
only the page title with no extractable body content on fetch, replaced
with the AWS CodeDeploy deployment-configurations and rollback pages
above, which returned full, readable, and more directly relevant content
(concrete predefined canary/rollback mechanics rather than general
whitepaper prose). A second attempt at Google Cloud's general
architecture-strategies landing page
(`docs.cloud.google.com/architecture/application-deployment-and-testing-
strategies`) returned only navigation-menu content with no relevant body
text, replaced with Google Cloud Deploy's specific canary-strategy page,
which returned full, directly relevant content instead.

## Live-model-testing disclosure

Re-checked fresh this session: `curl -m 10 http://localhost:11434/api/tags`
responded normally, confirming the installed model (`llama3.2:latest`,
Ollama `0.30.11`). Per the handoff brief's own honest framing, this
chapter's subject (routing/decision logic around a change) doesn't fit a
live test the way Chapters 9's and 10's own subjects (raw call timing,
induced failure shapes) did — this is stated directly in the lesson
rather than glossed over. A genuine fit was found and attempted for
real rather than forced or fabricated: simulating Section 4's canary
promote/rollback decision against real measured latency numbers.

Since only one local model is installed, two real, differently-configured
request slices against that same model stood in for a canary's two
traffic populations (a genuine, disclosed limitation, not a true
two-version A/B): a "primary" slice (`num_predict=20`, 5 real live calls)
and a "canary" slice (`num_predict=120`, 5 real live calls, allowing
longer generations), both on 2026-08-22. Real measured results: primary
latencies 2891ms, 3158ms, 3283ms, 3709ms, 4577ms (mean 3524ms); canary
latencies 4041ms, 5569ms, 7935ms, 8309ms, 9485ms (mean 7068ms) — a real
~2.1x latency increase, fully explained by longer real generations
(canary `eval_count` ranged 23-67 tokens versus primary's fixed 20 —
not a fabricated regression). Fed into this session's real
`canary_decision()` function with `min_sample_size=200`: it correctly
returned `"hold"`, because five real calls per slice is genuinely too
small a sample to trust — exactly the discipline the function's
sample-size gate exists to enforce, demonstrated against real numbers
rather than asserted in the abstract. Disclosed honestly in the lesson
itself: had this same ~2.1x ratio held at a real production sample size,
it would exceed the 1.3x rollback ceiling and trigger a real rollback —
this session's own n=5 is correctly too small to make that call yet,
which is the finding worth keeping, not a limitation to smooth over.

The exercises/practice/project's own classification-and-arithmetic
functions (`canary_decision()`, `rollback_should_trigger()`,
`is_config_deployable()`, `canary_slice_size()`, `rollback_restorability()`)
were executed for real this session and their solution files verified to
score perfectly (exercises: 17/17; practice: 8/8; project: 9/9
structural checks), and the lesson's own four code examples
(`shadow_compare()`, `canary_decision()`, `rollback_should_trigger()`,
`is_config_deployable()`) were separately run against multiple real test
scenarios each, described in full in the lesson text and in the
self-critique above.

## Local validation run this session

```
bash scripts/local_check.sh
```

All 6 checks passed: required folders present; no placeholder text;
Python syntax clean across all `chapters/**/*.py` files; every
`exercises/solution.py`, `practice/solution.py`, and `project/
solution.py` under `chapters/` (including Chapter 11's own three) ran
without error; JS syntax clean and every chapter `path`/module
`examPath` in `assets/chapters-data.js` resolves to a real file
(including Chapter 11's newly-added `path`); no likely secrets found.

## Registration and site-staleness check, done before adding Chapter 11

Per this course's own standing discipline (three of the last four
sessions have each found and fixed a real staleness gap this way), all
four locations named in the handoff brief were checked independently
this session, before adding Chapter 11's own entries — not assumed clean
because a recent session found them clean, and not skipped because
"Chapter 10's session already checked most of these":

- **`assets/chapters-data.js`**: Chapter 10's entry already had a
  correct `path` (confirmed, no fix needed). Chapter 11's own entry
  existed as a placeholder with no `path` (expected, since it hadn't
  shipped yet) and was given one this session.
- **`index.html`**: hero stats correctly read "10 of 13 chapters live" /
  "4 of 6 modules complete," and the "All Chapters" intro paragraph
  correctly described Chapters 1-10 as live and Module 4 as complete
  through Chapter 10's own reliability engineering — **already current,
  no staleness found**, updated this session only to reflect Chapter
  11's own addition (11 of 13, still 4 of 6 modules complete, since
  Module 5 needs Chapter 12 too).
- **`docs/curriculum/index.html`**: both the chapter-card grid (Chapter
  10 correctly marked "Live" with a working link) and the page's own
  separate `<p class="lede">` summary paragraph below the grid (correctly
  describing Chapters 1-10 as live and Module 4 as complete, with no
  leftover reference to any earlier chapter's stale status) were
  **already current for the pre-Chapter-11 state, no pre-existing
  staleness found** — this is the first session in this repo's history
  where this specific location (found stale during Chapter 10's own
  session, previously stale since before Chapter 9 shipped) was checked
  and found already correct for the state it described, rather than
  needing a fix. Updated this session, as routine registration work (not
  a staleness fix), for Chapter 11's own addition: the chapter-card moved
  from "Chapter 11 — Soon" with no link to "Chapter 11 — Live" with a
  working link, and the lede paragraph's own count was updated from
  "Chapters 1-10 are live" to "Chapters 1-11 are live," with a new
  sentence noting Module 5 has started with Chapter 11's deployment
  patterns (Module 5 itself remains incomplete until Chapter 12 also
  ships).
- **`README.md`**: the "Current status" section correctly read
  "Chapters 1-10 are live... Module 4... [is] all fully built," matching
  reality — **already current, no staleness found**. This is the first
  session where this location (found stale during Chapter 10's own
  session, unchanged since before Module 1 was even completed) was
  checked and found already correct. Updated this session only to add
  Chapter 11's own line.

**No staleness gap was found in any of the four locations this session**
— a genuinely different result from Chapter 10's own session, which
found two real, previously-undetected gaps in exactly two of these four
locations. This does not mean the check can be skipped in a future
session: it confirms the opposite point the handoff brief itself made —
a clean result in one session is not evidence a later session's gap
can't exist, since gaps have appeared in different locations across
different sessions with no consistent pattern (Chapter 6: `chapters-
data.js`; Chapter 7: `index.html`'s hero stats/intro; Chapter 10:
`docs/curriculum/index.html`'s lede and `README.md`'s status section;
Chapter 11: none found). Each location was still checked independently
and directly this session, not assumed clean by inference from a prior
session's result.

## Module 5's own combined assessment — correctly not attempted this session

`docs/curriculum/CURRICULUM_MAP.md` states Module 5's assessment as a
"deployment-plan + observability-instrumentation review," spanning
Chapters 11 and 12. With only Chapter 11 built so far, this decision is
not yet evaluable the same way Module 4's assessment wasn't evaluable
until Chapter 10 existed — see `quality-audits/chapter-10-audit.md`'s
"Module 4 combined-assessment decision" section for that precedent's
full reasoning. This session correctly leaves the decision (build,
defer, or partially scope) to whichever session completes Chapter 12,
per the explicit build instruction not to attempt it here.
