# Chapter 3 Project Rubric: Version, Test, and Review a ClarityDraft Prompt Change

Grade your own completed `starter.py` against the five criteria below,
each worth up to 4 points (20 points total). See `README.md` for the
full scenario.

## 1. Composition map accuracy (0-4)

- **4:** `base_tone_instruction` and `base_format_rule` are correctly
  classified `shared`; all four claim-type blocks are correctly
  classified `isolated`; every reason explains the actual composition
  mechanism (which `compose()` call includes the piece), not a
  restatement of the label.
- **2:** Most pieces are classified correctly, but one or more reasons
  are generic ("this one is shared") rather than mechanism-specific.
- **0:** One or more base pieces are misclassified as isolated, or one
  or more category blocks are misclassified as shared, or reasons are
  missing/placeholder.

## 2. Versioning metadata quality (0-4)

- **4:** The commit message names what changed (the base tone
  instruction), why (the support lead's complaint), and signals that
  the two disclaimer-bearing categories were specifically considered —
  the same standard this chapter's lesson set for Priya's edit
  ("warm up base tone per support-lead feedback, ticket #4021," not
  "update prompt").
- **2:** A commit message is present and non-trivial but generic — it
  would apply to almost any prompt change, not specifically this one.
- **0:** No real commit message, or a placeholder like "update prompt."

## 3. Composition coverage and test-plan reasoning (0-4)

- **4:** Composition coverage correctly lists all four claim types (the
  one objectively checkable fact in this project). The before/after
  test plan correctly flags `health` and `liability` as carrying real
  regression risk and `auto`/`home` as lower risk, with reasons that
  name the actual mechanism — a warmer tone instruction composed
  alongside a required, verbatim disclaimer block, the same failure
  pattern as ReplyForge's `returns_refund` category in the lesson.
- **2:** Coverage is correct, but the test-plan risk flags are reversed,
  incomplete, or reasoned generically rather than tied to the
  disclaimer mechanism.
- **0:** Coverage is wrong (misses a claim type), or the test plan
  doesn't distinguish disclaimer-bearing categories from the other two
  at all.

## 4. Diff-review findings (0-4)

- **4:** At least two real findings are present, both on `health` and
  `liability` specifically, each explaining a concrete, plausible
  failure mode this exact tone change could cause (softened/paraphrased
  privacy language for health; apologetic, fault-implying language for
  liability) — not a copy of the lesson's returns_refund finding with
  find-and-replace.
- **2:** Findings are present but vague ("this could be risky") without
  naming the specific mechanism for each claim type.
- **0:** Fewer than two real findings, or findings target claim types
  with no disclaimer (auto/home) instead of the two that actually carry
  one.

## 5. Rollout sequence validity (0-4)

- **4:** A strictly ascending sequence of at least 3 stages, starting at
  10% or less and ending at 100% — a real staged plan, not a single
  jump from 0 to 100.
- **2:** A valid sequence structurally, but with too few stages (e.g.
  jumping straight from 5% to 100%) to reflect genuine staged
  observation.
- **0:** Not ascending, doesn't end at 100%, or fewer than 3 stages.

## Passing bar

**16/20 (80%)** or higher, with no single criterion scoring 0, is a
passing response for this chapter's own self-graded check.

## How this rubric was used to grade `solution.py`

Run `python3 solution.py`. It passes the structural self-check with no
errors (all 6 pieces classified, versioning metadata present, coverage
matches all four claim types, test plan covers all four, two real
findings, valid rollout sequence). On the four judgment criteria: the
composition map correctly separates the two shared base pieces from the
four isolated category blocks with mechanism-specific reasons
(criterion 1); the commit message names the specific change, its
motivation, and the two disclaimer-bearing categories that need extra
scrutiny (criterion 2); the test plan correctly flags `health` and
`liability` as carrying real regression risk tied to their disclaimer
blocks, distinguishing them from `auto`/`home` (criterion 3); the
diff-review findings name the specific plausible failure mode for each
of the two at-risk categories, directly parallel to but distinct from
ReplyForge's returns_refund failure in the lesson (criterion 4); and the
rollout sequence (5, 20, 50, 100) is a real four-stage staged plan
(criterion 5) — a full 20/20 reference response.
