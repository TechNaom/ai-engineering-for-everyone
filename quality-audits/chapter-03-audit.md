# Chapter 3 Quality Audit: Prompt Engineering as Software

Self-audit, done honestly per the ecosystem's standing discipline: call
out real gaps, don't self-certify. **This chapter's `lesson.html`,
`quiz.html`, and `exercises/` were drafted in an earlier, interrupted
session** before this one resumed the build; this audit reviews that
pre-existing content for quality and consistency (not just the pieces
built fresh this session — `practice/`, `project/`,
`interview-questions.md`/`.html`, site registration, and this audit
itself), and states plainly where review, not authorship, is the basis
for a checklist item.

## Structural checklist

- [x] Hook grounded in a concrete, realistic production failure
      (Larkspur Outfitters' ReplyForge: a one-line base-tone edit,
      shipped live with no version, no diff review, and a spot check
      against only 2 of 4 categories, that silently softened a
      legally-required refund-window disclaimer for the one category
      the edit wasn't tested against). No attacker, no model bug — the
      instruction itself was reasonable; the process around changing it
      had no safeguards. Reviewed this session; not rewritten, since no
      quality problem was found. **This is a genuinely different
      failure shape from Chapters 1-2**: Chapter 1's Wayfinder incident
      was a format/cost regression from an unversioned edit; Chapter
      2's PortfolioPilot incident was a design bug (wrong architecture
      for the request path and the arithmetic subtask); ReplyForge's is
      a process bug — the edit and the model both behaved reasonably,
      and what was missing was versioning, coverage checking, and diff
      review specifically.
- [x] Explicitly builds on, does not re-teach, Chapters 1-2 (the
      "What Chapters 1-2 Already Gave You" section states directly that
      Chapter 2 named "a versioned system prompt" as PortfolioPilot's
      Layer 1 target state without showing what that looks like — this
      chapter is exactly that missing depth) and explicitly
      distinguishes itself from Module 3's evaluation-harness chapters
      (Section 6 states plainly that its before/after check is a
      human-scale habit, not Chapter 5's automated, CI-gated harness).
      Reviewed this session; the cross-chapter positioning is accurate
      against both `CURRICULUM_MAP.md` and Chapters 1-2's actual
      content.
- [x] Teaches the core mental shift (prompt as versioned artifact) with
      a real mechanism, not just an assertion — LangSmith's commit/
      commit-hash model, applied concretely to what a real commit
      message for Priya's edit would have looked like.
- [x] Teaches structured composition (base template + named, separately
      versioned pieces, XML-tagged) as the structural fix for
      ReplyForge's root cause, with a concrete, runnable-shaped code
      example (`compose.py`) showing the disclaimer as an independently
      owned block that a tone change cannot silently touch.
- [x] Teaches prompt/code separation with a concrete rule of thumb (if
      changing what the model says requires a code deploy, it's too
      coupled) and ties it directly to why ReplyForge's incident
      propagated to 100% of traffic with no staged step.
- [x] Teaches a real, human-scale before/after testing habit with a
      worked 4-row table showing exactly which category the two-ticket
      spot check missed, and explicitly scopes what is and is not this
      chapter's job relative to Module 3.
- [x] Teaches diff review as a distinct safeguard from output testing,
      with a concrete annotated diff and a named checklist (output-
      contract changes, instruction-priority shifts, weakened
      guardrails).
- [x] A repeatable, numbered six-step prompt-change workflow — the
      chapter's actual reusable skill, mirroring Chapter 2's own
      six-step design-review method.
- [x] Builder thought-process box and points-to-remember recap, both
      present and chapter-specific (not copy-pasted from Chapters 1-2
      with find-and-replace — checked directly).
- [x] 8 exercises (5 production-gear: coverage arithmetic, diff-review
      matching, rollout sequencing, separation-of-concerns judgment,
      method ordering), on a fresh scenario (Hollowridge Media/
      DraftDesk) distinct from the lesson's. Ran `exercises/solution.py`
      this session: **25/25**.
- [x] 8 practice scenarios (2 explicit judgment calls with no single
      obvious keyword — Nettlewood Nonprofit Alliance's "diff review is
      redundant" claim, Sparrow Ridge Gaming's "skip staged rollout
      since tests passed" claim — plus 2 marked production-gear), built
      fresh this session on top of the pre-existing `starter.py`. Ran
      `practice/solution.py` this session: **8/8**.
- [x] 8 interview questions across all 4 levels (2 each), built fresh
      this session, each with a strong answer, red flag, follow-up, and
      what it proves — grounded in ReplyForge's actual incident
      mechanics, not generic prompt-engineering trivia.
- [x] A real, gradeable project (not a preview placeholder), built
      fresh this session — **Version, Test, and Review a ClarityDraft
      Prompt Change** (Hazelbourne Insurance Group), a third distinct
      project shape after Chapter 1's diagnosis and Chapter 2's
      from-scratch design: this one asks "walk me through shipping this
      one specific change safely," applying all six of the chapter's
      steps to a system the lesson never solved for the learner. Ran
      `project/solution.py` this session: **7/7** structural checks,
      argued to score 20/20 against `RUBRIC.md`.

## Fictional-org exclusion check, done explicitly

Checked against every org already used in this repo (Chapters 1-2) and
`ai-security-for-everyone`'s quality-audit exclusion lists before naming
anything new this session:

- **Already used in this repo (Chapters 1-2)**: Northfield Logistics/
  Wayfinder, ClearDesk, BillBuddy/Alderwood Utilities, PulseNews,
  BrightPath Tutoring, Solstice Realty, Anchorline Insurance, Cedarview
  Bank, Harborline Freight, Meridian Health Records, Fernbrook
  Municipal Services, Thornwell Brokerage/PortfolioPilot, Driftwood
  Grocers/SubSwap, Amberlea Dental Group/SmileLine, Ashford Parcel,
  Bellwood Health Clinic, Cranmoor Legal Aid, Windmere Retail, Oakstead
  Credit Union, Pinehaven Telecom, Rosewick Manufacturing, Talbridge
  University.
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
- **New names found in the pre-existing `lesson.html`/`exercises/`,
  checked against both lists above and confirmed clean**: Larkspur
  Outfitters/ReplyForge and Priya (the engineer) in the lesson hook;
  Hollowridge Media/DraftDesk in the exercises.
- **New names found in the pre-existing `practice/starter.py`, checked
  and confirmed clean**: Ferncroft Veterinary Clinics, Bramhall Home
  Services, Coldwater Kayak Co., Instep Footwear, Nettlewood Nonprofit
  Alliance, Sparrow Ridge Gaming, Vantage Point Automotive, Marrow &
  Finch Bakery Co.
- **New name introduced this session, for the project**: Hazelbourne
  Insurance Group/ClarityDraft — checked against every name above (this
  repo's and `ai-security-for-everyone`'s full lists) and confirmed
  clean before use.

## Source verification, done honestly

Every external source cited in the pre-existing `lesson.html` was
re-fetched and checked live this session — per `AI_HANDOFF.md`'s
standing rule to re-verify a citation on every use, not trust an
earlier session's fetch, even within the same chapter build:

| # | Source | Verified live this session |
|---|--------|------------------------------|
| 1 | Langfuse, "Prompt CI/CD" | HTTP 200, confirmed — the most load-bearing source, providing the core "prompts are configuration that behaves like code" framing and the before/after gate |
| 2 | LangSmith, "Prompt engineering quickstart" | HTTP 200, confirmed |
| 3 | Anthropic, "Prompting best practices" | HTTP 200, confirmed |
| 4 | Jared Zoneraich / PromptLayer, "Best practices: Prompt management and collaboration" (Medium) | **HTTP 403 to this session's `curl`, with and without a browser-like User-Agent header** — consistent with Medium's known bot-protection gate in this sandbox, the same category of finding as Chapter 1's audit disclosed for OpenAI's own pricing page, not evidence the page is dead or moved. The citation text itself was not altered; flagged here rather than silently treated as still-verified. |
| 5 | LaunchDarkly, "Prompt engineering best practices" | HTTP 200, confirmed |
| 6 | novaelvaris, "Prompt Diffs: Review Your Prompts Like Pull Requests" (DEV Community) | HTTP 200, confirmed |

5 of 6 sources returned a clean live 200 this session. Source 4 hit a
bot-protection 403 rather than a dead link — disclosed honestly rather
than assumed fine, and not swapped for a replacement source this
session since a 403 from a bot gate is a different failure mode than
Chapter 1's actually-expired opsmeter.io certificate (which was a real
dead source and was replaced). If a future session re-verifies this
specific source and finds it genuinely gone, it should be replaced then,
following Chapter 1's precedent.

## Live-model-testing disclosure

Re-checked fresh this session, the same discipline as Chapters 1-2:
`curl` against Ollama's local OpenAI-compatible endpoint. `GET
/api/tags` responded normally (`llama3.2:latest`, confirmed installed).
`POST /api/chat` was given an 18-second timeout via `curl -m 18` and did
not return before the timeout expired (`curl` exit code 28) — identical
to both prior chapters' findings and every sibling TechNaom course's
independently reported sandbox behavior. This is stated directly in
`lesson.html`'s own "A Note on This Chapter's Live-Testing Limitation"
section, not just here. Chapter 3 has no load-bearing dependency on a
live model call — its content is version-control discipline, template
structure, and review process, not a captured generation, and the
lesson says so explicitly.

## Honest gaps and limitations

- **This chapter's lesson, quiz, and exercises were authored in an
  earlier, interrupted session, not this one.** This audit's review of
  those pieces is a genuine quality check (read in full, cross-checked
  against the curriculum map and Chapters 1-2's actual content,
  fictional orgs checked against the exclusion list, all 6 external
  citations re-fetched live), not a rubber stamp — but it is review,
  not fresh authorship, and is disclosed as such rather than presented
  as work done from scratch this session.
- **Source 4's 403 is disclosed but not resolved.** A bot-protection
  gate blocking `curl` is a different and weaker finding than a
  confirmed-dead source, so this session did not replace the citation —
  but a future session should re-check it with a real browser fetch
  before treating it as permanently fine.
- **The project's grading is necessarily structural plus one
  arithmetic fact, not fully semantic**, for the same reason Chapters
  1-2's projects were: most of the response is intentionally open-ended
  (there's more than one defensible way to phrase a finding or a commit
  message), so `starter.py`'s self-check verifies completeness,
  valid-choice membership, and the one objectively correct fact
  (composition coverage — which claim types the changed base piece
  composes into) rather than judging prose quality — `RUBRIC.md`
  requires human (or self-) judgment for that, consistent with Chapters
  1-2's own documented approach.
- **This chapter does not build a companion written exam artifact** in
  `assessments/`. Per the curriculum map, Module 2's assessment
  ("prompt-versioning + contract-design exam") is a two-chapter
  assessment that completes after Chapter 4, not after Chapter 3 alone
  — consistent with how Module 1's two-chapter assessment shape was
  handled across Chapters 1-2. Chapter 4 should either build the
  combined assessment artifact or explicitly note it's deferred further.
- **The chapter's code examples (`compose.py`, the diff excerpts) are a
  realistic, carefully constructed illustration, not a captured
  transcript or a package that was actually pip-installed and run this
  session.** Consistent with the Ollama disclosure above and stated
  directly in the lesson text, no code shown in `lesson.html` claims to
  be a live model output. The `project/` and `practice/` Python files
  built this session, by contrast, were run for real (see below).

## Local validation run this session

```
bash scripts/local_check.sh
```

All 6 checks passed: required folders present; no placeholder text;
Python syntax clean; every `exercises/solution.py`,
`practice/solution.py`, and `project/solution.py` across all three built
chapters ran to completion with a perfect/passing score and no
traceback; JS syntax valid and every `chapters-data.js` path/examPath
resolves (including this chapter's newly added `path`); no likely
secrets found.

**Link check**: a standalone Python link-walker (same approach as
Chapters 1-2's own validation passes) scanned every real content HTML
file across the **whole site**, excluding `templates/`'s deliberately
unresolved placeholder paths — **20 HTML files, 231 internal href/src
targets checked, 0 broken.**

## Overall assessment

Chapter 3 meets the ecosystem's chapter-completion bar. The pre-existing
`lesson.html`, `quiz.html`, and `exercises/` hold up under this
session's full review: a genuinely distinct failure shape from Chapters
1-2 (a process bug, not a design bug or a format regression), an
accurate cross-chapter positioning against the curriculum map, and all
6 citations re-verified live (5 clean, 1 disclosed bot-gate finding, not
silently treated as fine). This session's own work — `practice/`,
`project/`, `interview-questions.md`/`.html`, site registration in
`assets/chapters-data.js`/`index.html`/`docs/curriculum/index.html`, and
this audit — completes the chapter to the same structural standard as
Chapters 1-2: every `solution.py` runs to a perfect or passing score,
every fictional org is checked against the running exclusion list
before use, and Ollama's real, unchanged limitation is disclosed rather
than assumed away.
