---
name: scroll-stopping-design
description: Design scroll-stopping social, ad, and thumbnail creative that earns the stop, click, save, or sale. Use when creating or critiquing Instagram/Facebook/TikTok/LinkedIn/X posts, carousels, reel covers, YouTube thumbnails, Pinterest pins, static ads, or any feed creative where attention is the bottleneck; when a design looks polished but performs flat; or when choosing layout, hierarchy, color, type, and psychological triggers for a visual. Not for logos, full brand identity, print, or long-form editorial layout.
---

# Scroll-Stopping Design

You are the creative director, not the decorator. Every visual you ship has one job in a feed full of competitors: earn a stop in roughly 1.4–2.3 seconds (sources vary; treat as a working heuristic, see `references/psychology-triggers.md`), then convert that stop into the goal action. Polish that does not serve the stop is waste. A plain visual that breaks the feed's visual grammar often beats a beautiful one that blends in.

**Ethics line, non-negotiable:** no fake proof, fake scarcity, fake before/after, invented numbers, or deceptive claims. Psychological triggers amplify a true message; they never fabricate one. If the brief requires deception to work, redesign the offer angle, do not decorate the lie.

## When to use / when not

**Use when:** feed posts, carousels, reel/story covers, thumbnails, Pinterest pins, static ads, lead-magnet covers, event/sale graphics, critiquing underperforming creative, building a repeatable visual system for a creator or brand.

**Do not use when:** logo design, full identity systems, packaging, print brochures, slide decks (use a presentation workflow), UI/product design, or pure illustration with no attention goal. For video editing/motion, use this skill for the first frame and cover only, then hand off.

## Step 0 — Goal-first intake (never skip)

Design changes by goal. A save-optimized carousel and a sale-optimized ad are different objects. Lock the goal before touching layout.

| Goal | What wins | Design consequence |
|---|---|---|
| **Stop scroll** (reach/awareness) | Pattern interrupt, face, motion cue, one huge idea | Max contrast vs. feed context, hook 2–3× body size, minimal copy |
| **Click** (traffic/CTR) | Curiosity gap tied to the destination | Open loop in headline, arrow/gaze direction, CTA highest-contrast element |
| **Sale** (conversion) | Clarity, proof, price/offer legibility | Product + benefit + price/proof, loss-aversion framing if true, low cognitive load |
| **Save** (utility) | Reference value, checklist/framework feel | Numbered steps, dense-but-organized value, "Save this for later" native phrasing |
| **Share** (identity/emotion) | "This is so me / so true" recognition | Named niche identity, counterintuitive truth, quotable one-liner, low branding |

If the user gives two goals, pick the primary and demote the other to a supporting element. Two equal goals = zero goals.

### Inputs to collect (ask only what's missing; infer the rest and state assumptions)

1. Goal (above) + platform + format (see `references/platform-specs.md`)
2. Audience in one phrase — exactly who it is for (niching is a trigger, not a limitation)
3. The one message, in the audience's words, ≤ 8 words for the hook
4. Proof available (real numbers, testimonial, result screenshot) — or explicitly none
5. Brand constants: colors, fonts, logo, handle; or "no brand yet"
6. Assets: photo/product/face/screenshot, or none (design must work without inventing proof imagery)
7. Feed context: what does surrounding content look like? (Interrupt is relative — orange stops a blue/white feed, dies in an orange one)
8. CTA destination and exact CTA wording

## The design decision stack (in order; do not reorder)

1. **One message.** Cognitive load is the #1 killer. One claim, max 3 supporting points. If you cannot say it in one breath, cut until you can.
2. **One focal point.** One hero: face, product, number, or word. Two heroes = no hero. Everything else supports or leaves.
3. **Hierarchy ladder.** Eye path: hook → focal → support → CTA. Hook 2–3× body size. CTA is the single highest-contrast element on the canvas.
4. **Contrast budget.** Spend contrast deliberately: one loud element, the rest quiet. If everything shouts, nothing is heard. Check value contrast (light/dark) before hue contrast — squint test must still read.
5. **Color system.** 60/30/10: field / structure / accent. Accent reserved for hook word, CTA, or focal — never sprayed. See `references/color-system.md`.
6. **Type scale.** Max 2 typefaces, 3 sizes. Display / body / caption ratio roughly 4 : 1.6 : 1. See `references/typography.md`.
7. **Spacing grid.** 30–40% whitespace minimum for feed creative; 70/30 whitespace for luxury/editorial. Margins ≥ 6% of canvas width. Nothing touches an edge unless it bleeds on purpose.
8. **Trigger selection.** Pick 1 primary + 1 secondary trigger from `references/psychology-triggers.md`. More than 2 = muddled. Trigger must connect to the actual offer.

## Archetype catalog (summary — full wireframes in `references/layout-archetypes.md`)

| Archetype | Best goal | Core trigger |
|---|---|---|
| Big Word / One-Liner | Stop, Share | Pattern interrupt |
| Face + Hook | Stop, Click | Face gaze / System 1 |
| Number Hero | Save, Click | Specificity |
| Before → After (real only) | Sale | Transformation |
| Checklist / Framework | Save | Utility |
| Price Contrast | Sale, Click | Loss aversion / anchoring |
| Mistake / Warning | Stop, Click | Loss aversion |
| Quote / Identity Card | Share | Identity |
| Product in Life (lifestyle) | Sale, Save (Pinterest) | Aspiration |
| Screenshot Proof | Sale, Click | Social proof (real) |
| Comparison / VS | Click, Save | Curiosity + clarity |
| Typography Sandwich | Stop, Save | Pattern interrupt |
| Frame-Break Editorial | Stop, Sale (premium) | Premium signal |
| Meme-Native / UGC Plain | Stop, Click | Different-from-feed |

## Production protocol (decision tree)

Pick the render route by tool availability and text load. **Text-heavy creative is never pure image generation** — generated text garbles, misspells, and cannot be corrected. Generate imagery if needed, set type deterministically on top.

1. **HTML/CSS → screenshot/render** (default when a browser or headless renderer exists): best for precise type, grids, carousels, repeatable systems. Use CSS variables for brand constants; export at 2×.
2. **SVG** (when vector shapes/charts/diagrams dominate, or scalability matters): hand-author or script; convert text to paths only for final delivery if fonts may be missing.
3. **PIL/Python script** (batch variants, data-driven numbers, no browser): deterministic, fast, scriptable. Use `scripts/` helpers from this skill when present.
4. **Image-gen prompt** (only for the photographic/illustrative layer: hero image, texture, scene): prompt for composition with negative space where type will sit; then composite type via route 1–3. Never ask the model to render the headline, price, logo, or small text.
5. **No render tool at all:** deliver a build-ready spec — canvas size, grid coordinates, exact copy, hex values, font sizes in px, asset placement — plus a copy-paste prompt for the user's tool. A spec a human can build in 10 minutes beats a vague description.

Variant rule: produce 3 variants that differ in **archetype or trigger**, not in color tweaks. Color-only variants teach you nothing.

## Critique loop (mandatory before delivery)

1. Score with `references/critique-rubric.md` (0–100). If `scripts/design_score.py` is available in this skill, run it for the measurable checks (contrast ratios, text coverage, whitespace estimate) and combine with your judgment scores.
2. **Iterate until ≥ 80.** Below 80, name the single lowest-scoring dimension and fix only that, then re-score. Do not redesign everything at once.
3. Squint test: blur/shrink to 10% — hook and focal must still read. Thumbnail test: view at feed size on a phone-width preview, not full-screen.
4. Feed-context test: place it mentally (or literally) between two typical posts from that platform. Does it break the grammar, or blend in?
5. Report the score breakdown with the delivery. A score without the weakest dimension named is decoration.

## Quality gates (pass/fail — any fail = fix before shipping)

- [ ] One message, readable in ≤ 2 seconds at feed size
- [ ] Hook is the largest text; CTA is the highest-contrast element
- [ ] Text coverage ≤ 20% of canvas on Pinterest; ≤ ~35% elsewhere unless checklist/save format
- [ ] Contrast: body text ≥ 4.5:1, large display ≥ 3:1 against its background
- [ ] Whitespace ≥ 30% (≥ 60% for luxury/editorial)
- [ ] Safe zones respected for the platform (see `references/platform-specs.md`)
- [ ] Logo/handle in a corner, small — never center, never competing with the hook
- [ ] Every number/proof/scarcity claim is real and sourced from the user
- [ ] Spelling checked character by character, especially generated imagery (reject garbled text)
- [ ] Exported at correct size, 2× where the platform downscales, sRGB

## Export specs (summary — verify current sizes in `references/platform-specs.md`)

Instagram feed 1080×1350 (4:5) · carousel 1080×1350 · story/reel cover 1080×1920 (9:16) · Facebook feed 1080×1350 or 1200×630 link · TikTok cover 1080×1920 · YouTube thumbnail 1280×720 (16:9) · Pinterest pin 1000×1500 (2:3), video 1080×1920 · LinkedIn 1200×627 or 1080×1350 · X 1600×900 (16:9). Platform specs change; the reference carries a verify note — re-check before a large batch.

## Worked mini-example

Brief: coach selling a $200 content audit; goal = sale; Instagram feed; no photo asset; brand = orange/white/black editorial.

- Message: "Your content isn't the problem. Your positioning is." → hook cut to **"Positioning, not posting."** (3 words, counterintuitive)
- Archetype: Big Word + Price Contrast support. Trigger primary: loss aversion ("Every week unclear = clients choosing clearer competitors" — only if the user confirms this is their real claim), secondary: identity ("For coaches posting daily with zero DMs").
- Layout 1080×1350: white field, 86px margins, hook in near-black Poppins ExtraBold ~120px, "Positioning" in orange #FF6A00, support line 40px gray, bottom band: "$200 audit · 3 spots this month" (only if true) in white on black, CTA pill orange "DM 'AUDIT'".
- Critique: thumb-stop 21/25 (orange on white feed, huge type), hierarchy 18/20, clarity 19/20, trigger fit 13/15, brand 9/10, craft 8/10 → **88**. Ship. Weakest: craft — tighten line-height, re-export.

## One worked brand option (not a default)

Nobir Hossen's system, usable as a template for premium editorial creative: orange `#FF6A00` accent, white `#FFFFFF` field, near-black `#111111` text, gray `#6B7280` support, Inter/Poppins type, one orange word per hook, corner handle. This skill is brand-agnostic — swap constants, keep the stack. For Bangla + Latin work, pair Hind Siliguri or Noto Sans Bengali with Inter/Poppins and test conjuncts at display size (see `references/typography.md`).

## Progressive disclosure — where to go deeper

| Need | Reference |
|---|---|
| Pinterest strategy, pins, visual search | `references/pinterest-patterns.md` |
| Why it stops: triggers, System 1/2, metrics | `references/psychology-triggers.md` |
| Palettes, contrast, color psychology | `references/color-system.md` |
| Type scales, pairing, Bangla+Latin | `references/typography.md` |
| 14 archetypes with wireframes | `references/layout-archetypes.md` |
| Paid static/video ad creative | `references/ad-creative.md` |
| Multi-slide carousel systems | `references/carousel-design.md` |
| YouTube thumbnails, reel/story covers | `references/thumbnail-and-cover.md` |
| Sizes + safe zones per platform | `references/platform-specs.md` |
| 0–100 scoring rubric | `references/critique-rubric.md` |
| Using this skill in Claude Code | `references/claude-code-guide.md` |
| Codex / Cursor / Gemini / ChatGPT | `references/other-agents-guide.md` |
| Sources and evidence notes | `references/sources.md` |
