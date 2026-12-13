# Example: Service-Offer Ad Creative (goal = sale)

**Brand:** Harbor & Pine — a fictional consulting practice. Every name,
number, and claim here is invented for teaching; the structure is the point.
**Placement:** Meta/Instagram ad, 4:5 (1080×1350).
**Audience:** solo consultants whose pipeline depends on referrals.
**Feed context:** polished agency ads with stock handshakes. The pattern
interrupt is plain, dark, type-led creative that names the pain in five words.

## The brief, locked

- **One message:** your empty calendar is a pipeline problem with a dated fix.
- **Trigger:** loss-aversion — "empty again" names a recurring loss, not a
  promised gain. The offer resolves it, so the tension is honest.
- **Claims (2, both true by offer design):** "6-week sprint" (the product's
  length) and "Capped at 5 clients" (a real capacity limit the practice
  enforces — if the cap were invented to pressure clicks, it would be fake
  scarcity and banned by this skill).
- **CTA:** "Apply for the sprint" — application framing filters for fit and
  matches a capped cohort. The landing page must say the same thing.

## Full spec

Save as `harbor-pine-ad.json`:

```json
{
  "goal": "sale",
  "platform": "ad",
  "eyebrow": "For solo consultants",
  "headline": "Your calendar is empty again.",
  "accent_word": "empty",
  "subhead": "A 6-week pipeline sprint that turns your expertise into booked discovery calls.",
  "cta": "Apply for the sprint",
  "claims": ["6-week sprint", "Capped at 5 clients"],
  "colors": {"bg": "#0F1E2E", "headline": "#FFFFFF", "accent": "#FFC24B", "cta_bg": "#FFC24B", "cta_text": "#111111"},
  "whitespace_pct": 34,
  "focal_points": 1,
  "trigger": "loss-aversion",
  "brand": {"name": "Harbor & Pine", "handle": "@harborandpine"},
  "width": 1080, "height": 1350
}
```

## Reproduce it

```bash
python3 scripts/design_score.py harbor-pine-ad.json
python3 scripts/render_card.py harbor-pine-ad.json -o harbor-pine-ad.png
python3 scripts/contrast_check.py "#FFFFFF" "#0F1E2E" "#111111:#FFC24B"
```

## Score breakdown (actual `design_score.py` output)

**98/100 [Scroll-stopper]**

| Criterion | Points | Why |
|-----------|--------|-----|
| Headline hook length | 15/15 | 5 words: readable inside the hook window |
| One message (claim count) | 13/15 | 2 claims: still focused |
| Headline contrast | 15/15 | #FFFFFF on #0F1E2E = 16.86:1 (WCAG AAA) |
| CTA presence + contrast | 15/15 | Label #111111 on #FFC24B = 11.75:1; CTA block vs background = 10.49:1, the button pops |
| Whitespace | 15/15 | 34%, inside the 30–40% band |
| Single focal point | 10/10 | The headline type itself; nothing competes |
| Trigger + goal fit | 10/10 | Loss-aversion fits a sale goal |
| Support hierarchy | 5/5 | Subhead 12 words, supports without competing |

## Critique: why this works, and its weakest point

- **Hierarchy reads in order:** eyebrow qualifies the audience ("for solo
  consultants" — wrong viewers self-exclude, which is good for ad spend),
  headline lands the pain, accent word "empty" is where the eye stops,
  subhead names the mechanism, chips carry the two claims, CTA is the
  highest-contrast block on the card.
- **Dark card in a light feed.** Most B2B ads around it are white or stock
  photography; a deep-navy type card is the pattern interrupt. If the feed
  were mostly dark UGC video, this exact card would blend in — interrupt
  is relative to context, never absolute.
- **Weakest dimension:** claim count (13/15). Two claims is fine, but
  "Capped at 5 clients" does double duty as proof and pressure. It survives
  only because the cap is real. The moment capacity opens up, the chip must
  change or the ad becomes the fake-scarcity pattern this skill bans.
- **What the score cannot see:** whether "empty calendar" is the audience's
  actual words. The heuristic checks structure; only the A/B test checks
  resonance.

## Variant B (one variable)

Change only the hook to a specificity trigger: "3 calls a week, or the
sprint is free." — only if that guarantee is real. Same layout, colors,
chips, CTA. Primary metric: CTR; guardrail: application quality. Decision
rules per `templates/ab-test-plan.md`.
