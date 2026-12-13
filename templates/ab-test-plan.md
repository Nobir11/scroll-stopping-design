# A/B Test Plan — One Variable, Honest Decision

Copy this file per test. A design test answers one question. If two things
change, you learn that *something* worked and nothing about what to repeat.

## The question

- **Hypothesis (one sentence):** "Changing ___ from ___ to ___ will raise
  ___ because ___."
- **Variable under test (pick ONE):** hook wording / focal image / background
  color / CTA text / CTA color / trigger / layout archetype / plain-UGC vs polished
- **Everything else stays identical:** audience, placement, budget split,
  landing page, posting time window, caption.
- **Goal + primary metric (pick the pair that matches):**

| Goal | Primary metric | Guardrail metric |
|------|---------------|------------------|
| stop / awareness | thumb-stop rate (3s views ÷ impressions) | negative feedback rate |
| click | CTR (link clicks ÷ impressions) | landing-page bounce |
| sale / lead | conversion rate (conversions ÷ clicks) | cost per result |
| save | save rate (saves ÷ reach) | unfollow rate |
| share | share rate (shares ÷ reach) | comment sentiment |
| follow | follow rate (follows ÷ profile visits) | unfollow rate |

## Variants

- **A (control):** spec file ___ score ___/100
- **B (challenger):** spec file ___ score ___/100
- **The single difference, stated exactly:** ___
- Both variants score ≥80 on `scripts/design_score.py` before spending.
  Testing a broken creative against a fixed one wastes the budget that
  could test a real question.

## Run rules

- **Split:** 50/50, same audience definition, no overlapping targeting.
- **Minimum sample before deciding:** at least ~1,000 impressions per
  variant for CTR/thumb-stop reads; at least ~30 conversions per variant
  before trusting a conversion-rate difference. Smaller samples are
  weather reports, not results.
- **Minimum runtime:** one full day cycle (24h) so both variants see the
  same hours; longer for low-traffic placements. Never decide on the
  first hour — early leaders flip constantly.
- **No peeking-and-stopping:** check delivery health (spend, errors)
  anytime; check the winner only at the pre-set decision point.
- **Budget guardrail:** kill either variant early only for policy issues,
  broken links, or spend anomalies — not for "looking weak" at hour two.

## Decision rules (set BEFORE launch)

- **Winner:** primary metric lifts ≥ ___% relative (10–20% is a sane bar
  for creative) at or beyond the minimum sample, with no guardrail breach.
- **Tie / inconclusive:** difference below the bar at max sample → keep the
  control (switching costs are real), log the learning, test a bigger swing.
- **Both lose:** both variants underperform the account baseline → the
  problem is the message or audience, not the execution. Go back to the
  design brief; do not A/B test cosmetics on a dead offer.
- **Winner's next test:** the winner becomes the new control; the next
  variable is ___.

## Results log

| Date | Variant | Impressions | Primary metric | Guardrail | Verdict |
|------|---------|-------------|----------------|-----------|---------|
|      | A       |             |                |           |         |
|      | B       |             |                |           |         |

- **Learning (one sentence, reusable):** ___
- **Applied where next:** ___

## Worked mini-example (fictional brand)

- **Hypothesis:** "Changing the hook from 'Premium coaching for consultants'
  to 'Referrals dried up. Now what?' will raise thumb-stop rate because
  loss-aversion names the pain the audience already feels."
- **Variable:** hook wording only. Same layout, colors, CTA, audience.
- **Primary metric:** thumb-stop rate. **Decision bar:** ≥15% relative lift
  at ≥2,000 impressions per variant, negative feedback under 1%.
- **Result:** A 18.2% stop rate, B 24.6% (+35% relative) at 2,300
  impressions each → B wins, becomes control. Next test: CTA text.
  (Numbers are illustrative of the format, not a benchmark promise.)
