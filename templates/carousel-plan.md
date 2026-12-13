# Carousel Plan — Save-Worthy Educational Carousel

Copy this file per carousel. A carousel is one argument told in slides:
slide 1 earns the swipe, the middle slides earn the save, the last slide
earns the action. Design every slide as its own scroll-stopper — any
slide can be the one the algorithm surfaces.

## The lock

- **Goal (pick ONE):** save / share / follow / click / lead
- **Platform + size:** Instagram 1080×1350 (4:5) / LinkedIn document 1080×1350 / other: ___
- **Audience + their live pain:** ___
- **One message (the whole carousel in one sentence):** ___
- **Trigger:** curiosity / specificity / identity / contrast / pattern-interrupt
- **Slides:** 7 is the default (hook, 5 value, CTA). Fewer if the argument is
  smaller; never pad to a number.

## Slide map

| # | Job | Headline (3–8 words) | Support (≤20 words) | Visual / focal point |
|---|-----|----------------------|---------------------|----------------------|
| 1 | Hook: stop + promise the payoff |  | Swipe cue: "Swipe →" bottom-right | Type as focal point |
| 2 | Name the pain precisely |  |  |  |
| 3 | The mistake / old way |  |  |  |
| 4 | The shift / new way |  |  |  |
| 5 | Step or proof point 1 |  |  |  |
| 6 | Step or proof point 2 |  |  |  |
| 7 | Recap + CTA |  | Save prompt + one action | CTA block, highest contrast |

Rules per slide:

- One idea per slide. If a slide needs two headlines, it is two slides.
- Headline ≤8 words, support ≤20 words, claims across the whole carousel ≤3.
- Same grid, margins, and type scale on every slide; vary the focal element
  so swiping feels like progress, not repetition.
- Whitespace 30–40% per slide. Dense slides get screenshotted by nobody.
- Slide 1 must work with zero context: no "Part 3", no unexplained jargon.
- The save prompt goes where value peaks (often slide 6 or 7), not only at
  the end. "Save this checklist" beats a generic "Save this post".
- No fake proof, fake scarcity, or invented numbers on any slide. A real
  small number beats a round invented one.

## Caption plan

- **First line:** restate the hook in different words (the caption is a
  second hook for people who read before swiping).
- **Body:** 3–6 short lines expanding slide 2's pain or slide 4's shift.
  Do not transcribe the slides.
- **CTA line:** one action, matched to the goal.
- **First comment (optional):** sources, links, or the detailed prompt/
  checklist the slides promised.

## Spec + score

Score slide 1 and the CTA slide as standalone creatives; they carry the
carousel. Score the middle slides for claim count and whitespace only.

```bash
python3 scripts/design_score.py slide-01-spec.json   # iterate to >= 80
python3 scripts/render_card.py slide-01-spec.json -o slide-01.png
python3 scripts/render_card.py slide-07-spec.json -o slide-07.png
```

- Slide 1 score: ___/100  Weakest criterion: ___
- CTA slide score: ___/100  Weakest criterion: ___
- Variant B for slide 1 (one variable changed): ___

## Worked mini-example (fictional brand)

**Goal:** save. **Audience:** Etsy sellers with traffic but no sales.
**One message:** your listing photos are fine; your first image answers the
wrong question.

| # | Job | Headline |
|---|-----|----------|
| 1 | Hook | "Traffic, but zero sales?" |
| 2 | Pain | "Shoppers decide in one glance" |
| 3 | Mistake | "Your first photo shows the product" |
| 4 | Shift | "It should show the outcome" |
| 5 | Step 1 | "Lead with the finished room" |
| 6 | Step 2 + save prompt | "Save this 3-photo order" |
| 7 | Recap + CTA | "Outcome first. Product second." |
