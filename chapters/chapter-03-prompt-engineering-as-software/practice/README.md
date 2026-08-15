# Chapter 3 Practice Bank: Prompt Engineering as Software

Eight short, independent scenarios, each its own fictional system —
none of them Larkspur Outfitters/ReplyForge (the lesson) or Hollowridge
Media/DraftDesk (the exercises) again. Each scenario is a few sentences
and one judgment call about this chapter's discipline. The point isn't
depth on one system (that's what the exercises did) — it's speed and
accuracy across many different systems, the way a real prompt-change
review actually feels.

## How to run

```bash
python3 starter.py
```

Fill in each `# TODO`, re-run, and watch your score climb.

## The eight scenarios

1. **Ferncroft Veterinary Clinics** — versioning: does an urgent,
   small, live-prompt fix under time pressure still need a real,
   named version?
2. **Bramhall Home Services** — separation: is tone text hardcoded
   inside a request-handling function a violation of the separation
   principle?
3. **Coldwater Kayak Co.** — composition coverage: should a before/
   after check run against just the complaint's category, or every
   category the changed piece composes into?
4. **Instep Footwear** — diff-review checklist: classify a removed
   safety-recommendation line.
5. **Nettlewood Nonprofit Alliance (judgment)** — is skipping a diff
   review because a before/after output check already passed sound
   reasoning?
6. **Sparrow Ridge Gaming (judgment)** — is skipping a staged rollout
   because before/after tests passed a sound decision?
7. **Vantage Point Automotive (production-gear)** — coverage
   arithmetic across six composed vehicle-category blocks.
8. **Marrow & Finch Bakery Co. (production-gear)** — access-control
   judgment for a legally-reviewed disclaimer edit.

## Checking your work

`score()` in both `starter.py` and `solution.py` grades your answers
automatically. `solution.py` scores a perfect 8/8.
