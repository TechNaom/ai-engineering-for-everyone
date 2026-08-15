# Chapter 3 Exercises: Prompt Engineering as Software

These exercises use a second scenario, deliberately different from the
lesson's Larkspur Outfitters/ReplyForge hook: **Hollowridge Media**, a
fictional digital publisher. Its "DraftDesk" tool drafts article
distribution copy across four channels — newsletter blurb, X/Twitter
post, Instagram caption, and a print pull-quote — all composed from one
shared base template plus a channel-specific instruction block for
each. Applying the chapter's discipline to a fresh tool, from scratch,
is the point. Recalling the lesson's ReplyForge answers by heart won't
get you through these.

## How to run

You'll need Python 3 installed. Check with:

```bash
python3 --version
```

Then run the starter file:

```bash
python3 starter.py
```

It prints a score report. Fill in each `# TODO`, re-run, and watch your
score climb toward the total.

## The eight tasks

1. **Composition identification** — classify four proposed DraftDesk
   changes as touching the shared base template or an isolated
   channel-only block.
2. **Versioning decision** — decide which of four actions require a new,
   named prompt version.
3. **(Production-gear) Coverage arithmetic** — compute the minimum
   number of before/after test cases a base-template change requires.
4. **(Production-gear) Diff-review checklist matching** — match four
   diff excerpts to the correct review-checklist category.
5. **(Production-gear) Rollout sequencing** — put a staged-rollout
   percentage sequence back in the correct order.
6. **(Production-gear) Separation-of-concerns judgment** — decide which
   of five items belong in the prompt layer versus application code.
7. **(Production-gear) Method ordering** — put four steps of Chapter 3's
   prompt-change workflow back into the chapter's correct order.
8. **(Production-gear) Safeguard completeness check** — confirm every
   required safeguard was completed before a DraftDesk prompt change is
   considered safe to ship.

## Checking your work

`score_exercise_*()` functions built into both `starter.py` and
`solution.py` grade your work automatically. Run either file directly to
see a score report. `solution.py` is the fully filled-in reference and
scores a perfect total when run.
