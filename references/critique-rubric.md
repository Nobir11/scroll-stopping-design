# Critique Rubric (0–100)

Score every deliverable before shipping. **Iterate until ≥ 80.** Fix the single lowest dimension first, re-score, repeat. Report the breakdown and weakest dimension with the delivery — a total without a weakest dimension is decoration.

Where `scripts/design_score.py` is available, run it for measurable inputs (contrast ratios, text coverage, whitespace estimate) and feed those into Craft and Hierarchy. The script measures; you judge.

## Weighted dimensions

### Thumb-stop — 25 pts
Would this break the feed's visual grammar in ~2 seconds?
- 21–25: Clear interrupt vs. named feed context; one focal reads at feed size; squint test passes.
- 14–20: Noticeable but blends on one dimension (color, scale, or polish level matches feed).
- 7–13: Competent but generic; could be any competitor's post.
- 0–6: Invisible in feed; no focal; hook unreadable at feed size.

### Hierarchy — 20 pts
Eye path hook → focal → support → CTA, in that order, without effort.
- 17–20: Hook largest, CTA highest contrast, whitespace ≥ 30%, path obvious at 10% zoom.
- 11–16: Path exists but one element competes (logo, second headline, busy photo).
- 5–10: Eye lands randomly; multiple equal-weight elements.
- 0–4: No discernible order; everything same size/weight.

### Message clarity — 20 pts
One message, understood in one read, in the audience's words.
- 17–20: ≤ 6-word hook, one claim, audience named or obvious, no jargon.
- 11–16: Clear after a second read; or two claims competing.
- 5–10: Vague benefit ("grow your brand") or feature list.
- 0–4: Cannot paraphrase the message after 2-second exposure.

### Trigger fit — 15 pts
1 primary + 1 secondary trigger, matched to goal, connected to the offer.
- 13–15: Trigger serves the goal (e.g. loss aversion for sale, utility for save) and the content pays it off.
- 8–12: Trigger present but generic or loosely connected to offer.
- 4–7: Trigger mismatched to goal (curiosity gap on a sale ad attracting non-buyers).
- 0–3: No trigger, or trigger requires deception (automatic fail — redesign, see ethics line).

### Brand / system — 10 pts
Constants applied consistently; recognizable in a series without reading the handle.
- 9–10: 3–5 constants locked (field, accent, type, motif, corner mark); accent reserved, not sprayed.
- 6–8: Brand present but inconsistent or overpowering the hook.
- 3–5: Logo slapped on generic design; no system.
- 0–2: Off-brand or brand elements fight hierarchy.

### Craft — 10 pts
Execution quality: contrast, spacing, alignment, type, export.
- 9–10: Contrast floors met (body ≥ 4.5:1, display ≥ 3:1), grid clean, safe zones respected, correct export size, spelling perfect.
- 6–8: Minor spacing/alignment slips; contrast passes.
- 3–5: Contrast failures, edge crowding, stretched imagery, JPG artifacts on type.
- 0–2: Garbled generated text, broken glyphs, wrong size/crop, spelling errors. (Any garbled text = cap Craft at 2 and re-render deterministically.)

## Score bands

| Band | Meaning | Action |
|---|---|---|
| 90–100 | Exceptional; feed-breaking and clear | Ship; save as reference example |
| 80–89 | Strong | Ship |
| 65–79 | Competent but flat | Fix lowest dimension; re-score. Do not ship for paid |
| 50–64 | Weak | Change archetype or trigger, not details |
| < 50 | Broken | Return to intake: goal/message/audience probably wrong |

## Worked example — strong (88)

Coach audit ad, Instagram 1080×1350, Big Word + Price Contrast (see SKILL.md mini-example).
- Thumb-stop 21/25 — huge type + orange accent breaks white/blue feed; no face costs a few points.
- Hierarchy 18/20 — hook dominant, CTA pill highest contrast; support line slightly close to price band.
- Clarity 19/20 — "Positioning, not posting." plus named audience.
- Trigger fit 13/15 — loss aversion + identity, both tied to the audit offer.
- Brand 9/10 — constants locked, corner handle.
- Craft 8/10 — contrast passes; line-height tight on support line.
- **Total 88 → ship.** Weakest: craft.

## Worked example — weak (47)

Agency "We offer social media services!" post: stock team photo, logo top-center large, five service bullets in 28px text, blue gradient field, "Contact us today" in low-contrast white.
- Thumb-stop 8/25 — blue gradient + stock photo matches every agency post in feed.
- Hierarchy 7/20 — logo largest; bullets equal weight; CTA lowest contrast.
- Clarity 8/20 — services list, no audience, no claim; nothing to paraphrase.
- Trigger fit 4/15 — no trigger; generic announcement.
- Brand 8/10 — on-brand, which is precisely the problem: brand over message.
- Craft 7/10 — contrast fails on CTA, text below minimum size.
- **Total 42 → broken.** Fix is not polish: return to intake, pick a goal and audience, switch archetype (Mistake/Warning or Number Hero), delete the bullet list.

## Critique protocol

1. Name feed context in one sentence before scoring thumb-stop.
2. Score at feed size (shrink preview), not full-screen.
3. Any ethics violation (fake proof/scarcity/before-after) = automatic fail regardless of total.
4. Iterate on lowest dimension only; re-score whole rubric after each fix (fixes can break other dimensions).
5. Stop at ≥ 80 or after 3 iterations — then escalate: the brief/offer may be the constraint, and say so plainly.
