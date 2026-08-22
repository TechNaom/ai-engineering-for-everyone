# Chapter 8 Quality Audit: Cost Engineering: Tokens, Caching, and Model Routing

Self-critique written the same session this chapter was built, following
the same honest-audit format as `quality-audits/chapter-01-audit.md`
through `quality-audits/chapter-07-audit.md`. This chapter starts Module 4
(Production Engineering: Cost, Latency, Reliability) — a module boundary,
not just a chapter boundary.

## What this chapter actually teaches, and what it deliberately doesn't

Chapters 5-7 closed Module 3 (Evaluation-Driven Development): a harness,
a calibrated judge with human review, and a merge-blocking regression
gate — all about catching a quality regression before users do. This
chapter doesn't build on that machinery directly; it's a genuinely
different subject. It teaches the three levers that explain almost every
out-of-control LLM bill: token waste (system-prompt overhead resent on
every call, unbounded conversation-history growth, output verbosity),
caching (exact-match, safe by construction but textual-only; semantic,
catching more repeats at a real, disclosed accuracy risk), and model
routing (classifier-based versus cascade, and the genuinely hard
underlying problem of deciding what a task "needs"). It deliberately does
**not** cover latency (streaming, batching, parallelism — Chapter 9's
scope) or reliability (retries, fallbacks, circuit breakers — Chapter
10's scope), and does not attempt Module 4's own combined assessment,
which spans all three chapters and is explicitly out of scope for this
session per the build brief.

## Self-critique, honestly

- **The hook's central mechanism (three compounding, individually-
  reasonable decisions, none of them a bug) is deliberately not a single
  root cause**, unlike some prior chapters' hooks. This is a considered
  choice: cost problems in real systems are rarely one mistake, and
  presenting Kettleford's bill as caused by one fixable bug would
  understate how these incidents actually happen. The trade-off is that
  the hook is less "gotcha"-shaped than, say, Chapter 7's Harrowgate
  incident — the lesson names this directly rather than pretending the
  hook has one clean twist.
- **The token-count and cost arithmetic is real but small-scale.** Every
  number in the lesson (the 350-token system prompt, the 3,902-token
  ten-turn conversation, the $0.0158/$0.0009/$0.0118 costs) was computed
  this session with a real tokenizer (`tiktoken`) against real, fixed
  prompt strings and real, live-fetched pricing — not estimated or
  recalled. What it is *not* is a captured trace from a real production
  system at real volume; the lesson is explicit that these are
  one-conversation numbers meant to be mentally multiplied by real daily
  volume, not a claim about what any real company's InsightLoop-shaped
  system actually costs per month.
- **The exercises, practice bank, and project use a self-contained
  arithmetic layer (`request_cost()`, `cache_savings()`,
  `routing_savings()`) rather than requiring `tiktoken` as a runtime
  dependency.** The lesson's own live-tested code uses `tiktoken` and
  discloses that choice directly; the hands-on artifacts instead operate
  on fixed, pre-stated token counts so `python3 starter.py` runs with the
  Python standard library only, no `pip install` required — the same
  fixture-based-arithmetic pattern Chapter 7's exercises used for its
  regression-report inputs. This is a deliberate reproducibility choice,
  not an oversight, and is disclosed here rather than left implicit.
- **The semantic-caching and routing sections lean on one source each**
  for their central statistics (Portkey's threshold accuracy/savings
  numbers; NeuralTrust's RouteLLM/FrugalGPT citations, which are
  themselves citing separate Berkeley and Stanford research this chapter
  did not independently re-verify beyond the secondary source). This
  mirrors the same secondary-citation pattern prior chapters have used
  for cited research (e.g., Chapter 7's FutureAGI glossary citing a
  broader regression-testing literature); it is disclosed rather than
  presented as this chapter having independently verified the underlying
  RouteLLM/FrugalGPT papers directly.
- **The project's grading is necessarily structural plus objectively-
  checkable architecture facts** (caching-type assignment, cost
  computation, routing decision, the routing-investment boolean, incident
  classification), not fully semantic — for the same reason every prior
  chapter's project was. The reasoning fields in Parts 1 and 4 are
  intentionally open-ended, so `starter.py`'s self-check verifies
  completeness and the facts with one correct answer, not prose quality.
  `RUBRIC.md` requires human (or self-) judgment for that.
- **The lesson's forward-link to Chapter 7's regression-gate concept
  ("a cost regression is a real regression too") is explicitly framed as
  optional context, not a dependency** — Chapter 8 does not require
  having read Chapters 5-7 to be understood, consistent with the module-
  boundary note in this session's build brief.

## Fictional-org exclusion check, done explicitly

Checked against every org already used in this repo (Chapters 1-7) and
`ai-security-for-everyone`'s own exclusion list (per
`quality-audits/chapter-07-audit.md`), extending rather than restarting
the running check:

- **Already used in this repo (Chapters 1-7)**: Northfield Logistics/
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
  Network/DispatchBrief.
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
  and confirmed clean**: Kettleford Analytics/InsightLoop (lesson);
  Vesterly Mutual Insurance/ClaimLine (exercises); Juniper Hollow
  Landscaping, Lindenmoor Realty Group, Underpass Regional Freight,
  Yarrowfield Veterinary Clinic, Zenith Coastal Aquarium, Ridgemont
  Public Library, Grovewell Bicycle Works, Ivywell Senior Care Network
  (practice bank, 8 orgs); Quorum Health Diagnostics Network/PanelBrief
  (project). Checked deliberately for near-collisions, and deliberately
  favored letters and roots under-used across both exclusion lists
  (J, L, U, Y, Z, R, G, I, V, Q, K) over the heavily-repeated roots (the
  many existing Th-, S-, C-, B-, F-, M-, P-, W-, and H- names across both
  lists): "Kettleford" checked against "Kestrel Peak" (only prior
  K-name) — shares no root beyond the letter K. "Vesterly" checked
  against "Vantage Point" and "Vaultridge" — shares only the "V" opening
  letter, distinct second syllable in both cases, the same standard
  Chapter 7's own audit applied to "Dunmore" vs. "Duskwater." "Ridgemont"
  checked against "Rosewick," "Redshaw," and "ResearchAssistant" —
  distinct root in every case. "Grovewell" checked against "Gladstone,"
  "Grantham," and "GreenCart" — distinct root. "Ivywell" checked against
  "Instep," "Ironwood," and "InsightsRAG" — distinct root. "Quorum
  Health" checked against "Quarrytown" and "QuickChat" — distinct root
  ("Quor-" vs. "Quar-"/"Quic-").

**11 new fictional orgs used this session** — the full list above, for
the next session's exclusion check to extend rather than restart.

## Source verification, done honestly

Every external source cited in `lesson.html` was fetched and read live
this session, on **2026-08-22**, none reused from a prior chapter's
citation set without re-verifying:

| # | Source | Verified live this session |
|---|--------|------------------------------|
| 1 | OpenAI, API pricing | Fetched and read live, clean. Direct source for GPT-4o/GPT-4o mini per-token pricing used throughout Sections 3-4 and 7's cost arithmetic. Original URL (`platform.openai.com/docs/guides/prompt-caching`) 301-redirected to `developers.openai.com` — the same host-move direction Chapters 2, 4, 5, and 7 have each independently found for OpenAI documentation, followed and disclosed. **Fetch date, flagged prominently as required: 2026-08-22 — pricing figures are accurate as of this date only.** |
| 2 | Anthropic, Pricing (platform.claude.com) | Fetched and read live, clean. Direct source for Claude Sonnet 5/Haiku 4.5 pricing and the full prompt-caching multiplier table (0.1x cache reads, 1.25x/2x cache writes). Original URL (`anthropic.com/pricing`) 301-redirected to `claude.com/pricing`, and the deeper documentation path redirected again to `platform.claude.com` — a two-step host move, disclosed. **Fetch date: 2026-08-22.** |
| 3 | OpenAI, Prompt caching guide | Fetched and read live, clean. Direct source for the exact-prefix-match mechanism and the 1,024-token minimum-prefix requirement. |
| 4 | Portkey, "Semantic Caching Thresholds and Why They Matter" | Fetched and read live, clean. Direct source for the similarity-threshold accuracy/savings trade-off figures and the silent-failure framing. |
| 5 | NeuralTrust, "LLM Model Routing: Route Queries to the Right Model Automatically" | Fetched and read live, clean. Direct source for the classifier-versus-cascade distinction and the RouteLLM/FrugalGPT results as cited by this secondary source (see self-critique above: the underlying Berkeley/Stanford papers were not independently re-verified beyond this citation). |

All 5 sources returned clean, readable, on-topic live content this
session. Two additional URLs were attempted and abandoned before landing
on the sources above, disclosed rather than silently dropped:
`openai.com/api/pricing/` returned an HTTP 403 (bot-protection gate, the
same failure mode Chapter 3 first documented) and was replaced with the
working `developers.openai.com/api/docs/pricing` URL; `martinfowler.com/
articles/llm-model-routing.html` (guessed, not confirmed to exist) and
`together.ai/blog/llm-caching` (guessed) both returned HTTP 404 and were
replaced with sources found via live web search instead of guessed URLs.

## Live-model-testing disclosure

Re-checked fresh this session, the same discipline as every prior
chapter: `curl` against Ollama's local endpoint. `GET /api/tags`
responded normally (`llama3.2:latest` confirmed installed). `POST
/api/chat` was given an 18-second timeout via `curl -m 18` and did not
return before the timeout expired (`curl` exit code 28) — identical to
every prior chapter's finding in this sandbox, with no exception yet, now
including this session's check for Chapter 8.

This chapter used the fallback this repo's own build notes anticipated
for exactly this outcome: rather than fabricate a cost simulation from an
unreachable live model call, every token count in the lesson was computed
for real this session with `tiktoken` (a deterministic tokenizer
library), against fixed, disclosed prompt strings — not requiring a live
model response to be honest, and cheaper and more truthful than a
narrated cost simulation would have been. The dollar costs computed from
those real token counts use the real, live-fetched pricing in Sources 1-2
above. The `ExactMatchCache` and `route_request()` functions shown in the
lesson were both executed for real this session against fixture inputs,
with asserted expected outputs — real, run Python, not narrated
pseudocode. The exercises/practice/project's own arithmetic functions
(`request_cost()`, `cache_savings()`, `routing_savings()`,
`request_cost_with_cache()`) were likewise executed for real this session
and their solution files verified to score perfectly.

## Honest gaps and limitations

- **The cost figures throughout this chapter are real per-request
  arithmetic, not a captured production trace.** Kettleford's,
  Vesterly's, and Quorum Health's specific token counts and incident
  descriptions are illustrative fixtures, disclosed as exactly that,
  consistent with every prior chapter's fixture-data pattern.
- **This chapter does not build a cost-regression gate**, despite naming
  the concept as a natural extension of Chapter 7's baseline-comparison
  discipline. That remains a named, not built, forward-pointer, the same
  restraint prior chapters used for concepts adjacent to but outside
  their own scope.
- **Module 4's own combined assessment ("applied cost/latency/
  reliability engineering exercise") was not evaluated or built this
  session**, per the explicit instruction that this decision belongs to
  Chapter 10 (or later), once all three of Module 4's chapters exist —
  the same discipline Module 3's assessment decision followed, evaluated
  only once Chapters 5-7 all existed.
- **Chapters 5-7's own registration entries in `assets/chapters-data.js`,
  `docs/curriculum/index.html`, and `index.html`'s hero-stats/intro copy
  were re-verified this session before Chapter 8's own entry was added**,
  per this chapter's build brief. All three were confirmed already
  current (7 of 13 chapters, 3 of 6 modules, Chapters 1-7 correctly
  described as live) — no staleness was found needing a fix this session,
  unlike the two prior sessions that each found and fixed a real gap
  (Chapter 5's missing `path`; `index.html`'s stale hero stats). This
  session's own additions (Chapter 8's `path` in `chapters-data.js`, the
  hero-stats and intro-copy bump to "8 of 13," and the roadmap page's
  Chapter 8 card flipped from "Soon" to "Live" with a working `href`)
  were added following the same pattern, and `README.md` was checked and
  found to contain no stale chapter/module count references needing a
  fix.
