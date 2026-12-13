# Color System

Color has three jobs, in order: **stop** (difference from feed), **direct** (accent marks hook/CTA), **signal** (category and price tier). If a color does none of these, remove it.

## The 60/30/10 structure

- **60% field** — background. Sets feed-difference and mood. White, black, or one saturated field color.
- **30% structure** — text, panels, photo mass. Carries hierarchy.
- **10% accent** — one hue, reserved for the hook word, CTA, or focal point. Accent sprayed everywhere directs nowhere.

One accent hue per creative. A second accent is allowed only as a functional signal (e.g. red for a real warning) and must be smaller than the primary accent.

## Contrast budget

- Spend contrast on one loud element; keep the rest quiet.
- **Value contrast (light vs dark) stops the scroll; hue contrast alone does not.** Squint test: convert mentally to grayscale — hook and focal must still separate from the field.
- Floors: body text ≥ **4.5:1**, large display text (≥ 24px bold equivalent) ≥ **3:1** against its background. Measure, do not eyeball. `scripts/design_score.py` checks pairs when available.
- Text over photos: add a scrim (black or white at 40–70% opacity), a solid band, or blur the photo region. White text on an unmodified photo almost always fails somewhere in the frame.

## Palette families (starting points, adapt to brand)

| Family | Field / Structure / Accent | Signals | Best for |
|---|---|---|---|
| Premium editorial | `#FFFFFF` / `#111111` / `#FF6A00` | Clarity, confidence, modern expert | Coaches, consultants, creators (Nobir Hossen worked option) |
| Charcoal authority | `#1A1A1A` / `#F5F0E8` / gold `#C9A227` | Authority, premium, finance/legal | High-ticket services, Pinterest authority pins |
| Glacier wellness | `#EDF4F7` / `#1E3A45` / `#7FB3C8` | Calm, clean, trustworthy | Skincare, sleep, health, SaaS calm |
| Joyful maximalism | Saturated field / white / complementary pop | Energy, fun, celebration | Food, kids, events, offers |
| Warning / mistake | `#FFFFFF` or black / `#111111` / red `#D92D20` | Danger, stop, error | Mistake/warning archetype — red used sparingly or it becomes wallpaper |
| Money / growth | Deep green `#0B3D2E` / cream / lime `#B7E332` | Growth, finance, freshness | Finance, business, eco |
| UGC plain | Phone-photo natural / black text / none | Native, unpolished, honest | Paid ads in polished feeds |

Rules that survive every palette:
- Accent on field must pass 3:1 at display size; if brand accent fails (e.g. pale yellow on white), put accent text on a dark chip or use the accent as a shape behind dark text.
- Never encode meaning in color alone (red/green pairs fail color-blind viewers; add icon, label, or position).
- Skin tones and product colors must stay truthful — do not grade a product into a color it is not. That is a deceptive claim in visual form.

## Feed-difference check

Name the dominant colors of the target feed, then choose a field that differs in value first, hue second. Examples: LinkedIn's blue/white → black field or orange accent stops; Instagram beauty's beige/pastel → saturated or black stops; YouTube's white UI → dark or saturated thumbnail fields separate from the page.

If brand color equals feed color (blue brand on LinkedIn), differentiate with value (much darker/lighter field), scale (huge type), or texture — do not abandon brand, change the dimension of difference.

## Series constants (mere exposure)

Across a series, lock 3–5 constants: field color, accent, display font, layout motif, corner mark position. Rotate the interrupt (hook, image, archetype). Recognition compounds; sameness fatigues. See `psychology-triggers.md`.
