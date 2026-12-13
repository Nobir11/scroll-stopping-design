# Example: Educational Instagram Carousel (goal = save)

**Brand:** Ledgerly — a fictional bookkeeping app for freelancers. Every
name and number here is invented for teaching; the structure is the point.
**Placement:** Instagram carousel, 4:5 (1080×1350), 7 slides.
**Audience:** freelancers who earn well and still panic every tax season.
**One message:** move 30% of every payment into a separate account the day
it lands, and tax season stops being an emergency.

## Slide map

| # | Job | Headline | Support |
|---|-----|----------|---------|
| 1 | Hook + save promise | "Freelancers: keep 30% aside." | "One separate account. One transfer per payment. No tax-season panic." + "Swipe →" |
| 2 | Name the pain | "Tax day should not surprise you" | "If the bill shocks you, the system failed in March, not April." |
| 3 | The mistake | "One account hides the truth" | "Business money and tax money in one balance always looks spendable." |
| 4 | The shift | "Separate it the day it lands" | "Same-day transfer, before the money feels like yours." |
| 5 | Step 1 | "Open a second account today" | "Label it TAX. No card attached. Boring on purpose." |
| 6 | Step 2 + save prompt | "Save this 3-step order" | "Payment lands → move 30% → pay yourself the rest." |
| 7 | Recap + CTA | "30% aside. Zero panic." | "Ledgerly automates the transfer. Link in bio." |

Design rules applied: one idea per slide, same grid and type scale
throughout, headline ≤8 words and support ≤20 words per slide, the save
prompt sits at slide 6 where value peaks (not only at the end), and slide 1
works with zero context if the algorithm surfaces it alone.

## Slide 1 spec (the slide that earns the swipe)

Save as `ledgerly-slide-01.json`:

```json
{
  "goal": "save",
  "platform": "instagram",
  "eyebrow": "Freelancer money basics",
  "headline": "Freelancers: keep 30% aside.",
  "accent_word": "30%",
  "subhead": "One separate account. One transfer per payment. No tax-season panic.",
  "cta": "Save this checklist",
  "claims": ["One account", "One transfer", "Zero panic"],
  "colors": {"bg": "#FFF8EC", "headline": "#1A1A2E", "accent": "#6C3CE9", "cta_bg": "#1A1A2E", "cta_text": "#FFFFFF"},
  "whitespace_pct": 36,
  "focal_points": 1,
  "trigger": "specificity",
  "brand": {"name": "Ledgerly", "handle": "@ledgerly.app"},
  "width": 1080, "height": 1350
}
```

## Reproduce it

```bash
python3 scripts/design_score.py ledgerly-slide-01.json
python3 scripts/render_card.py ledgerly-slide-01.json -o ledgerly-slide-01.png
# Slides 2-7: copy the spec, swap eyebrow/headline/subhead per the slide
# map, drop the CTA on middle slides, render each the same way.
```

## Score breakdown (actual `design_score.py` output)

**95/100 [Scroll-stopper]**

| Criterion | Points | Why |
|-----------|--------|-----|
| Headline hook length | 15/15 | 4 words, and the number does the specificity work |
| One message (claim count) | 10/15 | 3 claims: the ceiling. One must clearly lead |
| Headline contrast | 15/15 | #1A1A2E on #FFF8EC = 16.16:1 (WCAG AAA) |
| CTA presence + contrast | 15/15 | "Save this checklist" matches the save goal; label 17.06:1, block vs background 16.16:1 |
| Whitespace | 15/15 | 36%, inside the 30–40% band |
| Single focal point | 10/10 | The "30%" accent word is the landing spot |
| Trigger + goal fit | 10/10 | Specificity fits a save goal: a concrete number is worth keeping |
| Support hierarchy | 5/5 | Subhead 10 words, three short beats |

## Critique: why this works, and its weakest point

- **The number is the hook.** "Save more for taxes" is advice; "keep 30%
  aside" is a rule a freelancer can apply today, which is exactly what
  earns a save. Specificity is the trigger, and the carousel body actually
  delivers the system behind the number — curiosity connected to product.
- **Identity in the first word.** "Freelancers:" qualifies the audience in
  the hook itself, so the right viewer stops and everyone else scrolls
  without cost.
- **Weakest dimension:** claim count (10/15). Three chips — "One account /
  One transfer / Zero panic" — sit at the ceiling. The scorer's fix is to
  drop to 1–2. Here the three-beat rhythm mirrors the subhead and previews
  the 3-step order on slide 6, so the trade is deliberate; on a paid ad
  with colder traffic, cut "Zero panic" and keep the two mechanical claims.
- **Caption plan:** first line restates the hook differently ("The tax bill
  is not the problem. The missing transfer is."), body expands slide 3's
  mistake, CTA line asks for the save, first comment carries the 3-step
  order in text for people who never swipe.

## Variant B (one variable)

Change only slide 1's hook to identity + contrast: "Rich in March. Broke
in April." Same colors, chips, CTA, and slides 2–7. Primary metric: save
rate (saves ÷ reach); guardrail: unfollow rate. If the pain hook wins on
stops but loses on saves, specificity was the right trigger for this goal —
that distinction is the whole lesson.
