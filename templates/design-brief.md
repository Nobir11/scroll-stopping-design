# Design Brief — Scroll-Stopping Creative Intake

Copy this file, fill every line, then design. No design work starts until
Section 1 is locked: goal before layout, always. If an answer is unknown,
write "unknown" plus how you will verify it — never invent proof, numbers,
or audience facts to fill a gap.

---

## 1. The lock (required before any layout)

- **Goal (pick ONE):** stop / click / sale / lead / save / share / follow / awareness
- **Platform + placement:** (e.g. Instagram feed 4:5, Meta ad, Pinterest pin 2:3, LinkedIn document)
- **Audience, in one sentence:** who exactly, and what they were doing 10 seconds before seeing this
- **Feed context:** what does the surrounding feed look like? (polished ads / raw UGC / text posts / memes) — the pattern interrupt must interrupt *this* feed, not an imaginary one
- **One message:** the single thing a viewer must remember after 2 seconds
- **The action:** what the viewer does next, and where it happens (tap, save, DM, landing page URL)

## 2. The hook

- **Headline (3–8 words):** readable inside the ~1.4–2.3s hook window
- **Accent word:** the one word that carries the tension (gets the accent color)
- **Subhead (≤20 words):** resolves the hook's tension, names who it is for
- **Eyebrow/kicker (optional, ≤4 words):** category label, e.g. "FOR COACHES"
- **Trigger (pick ONE primary):** curiosity / pattern-interrupt / specificity / loss-aversion / social-proof / identity / contrast / novelty / honest-urgency
- **Curiosity check:** if curiosity is the trigger, does the product/landing page actually resolve it? (Unconnected clickbait is banned.)

## 3. Proof and claims (max 3, ideally 1)

List every claim the creative will make. Each must be true and checkable.

1. Claim: ___ Source/evidence: ___
2. Claim: ___ Source/evidence: ___
3. Claim: ___ Source/evidence: ___

- **Ethics check:** no fake proof, no fake scarcity, no fake before/after,
  no invented statistics, no countdown that resets. If a number appears,
  its source is written above.

## 4. Visual system

- **Brand colors (hex):** bg ___ headline ___ accent ___ cta_bg ___ cta_text ___
  (No brand yet? Run `scripts/palette.py "#RRGGBB"` and pick a scheme.)
- **Fonts:** headline ___ body ___ (bold grotesk for the hook; one family is enough)
- **Focal point (ONE):** face / product in use / big number / object / type itself
- **Imagery:** lifestyle/in-use beats product-on-white; plain/UGC often beats
  polished in ad feeds. What real asset exists? What must be generated?
  (Text is never set by image generation — type is deterministic: HTML/CSS, SVG, or PIL.)
- **Whitespace target:** 30–40% of the canvas
- **Contrast targets:** headline ≥ 4.5:1, CTA label ≥ 4.5:1, CTA block vs
  background ≥ 3:1. Verify with `scripts/contrast_check.py`.

## 5. CTA

- **CTA text (verb + outcome, ≤5 words):** e.g. "Book the free audit"
- **Required?** Sale/click/lead goals must have one. Save/share goals get a
  soft prompt ("Save this for later").
- **Destination matches the promise?** The click must land on what the hook promised.

## 6. Variants and test plan

- **Variant B (one variable changed):** hook / focal / color / CTA — pick one
- **Success metric:** thumb-stop rate, CTR, save rate, or conversion — pick the one the goal implies
- **Decision rule:** minimum impressions and the lift that declares a winner
  (see `templates/ab-test-plan.md`)

## 7. Spec + score (fill after designing)

- Creative spec JSON: `templates/creative-spec.json` copied and filled
- `python3 scripts/design_score.py spec.json` → score ___ /100 (iterate to ≥80)
- Weakest criterion: ___ Fix applied: ___
- Render: `python3 scripts/render_card.py spec.json -o creative.png`

---

### Worked mini-example (fictional brand)

- **Goal:** sale. **Platform:** Meta ad, 4:5. **Audience:** solo consultants
  whose referrals dried up. **Feed context:** polished agency ads.
- **One message:** a 14-day content pilot that books calls, or you do not pay.
- **Headline:** "Referrals dried up. Now what?" **Trigger:** loss-aversion.
- **Claims:** "14-day pilot" / "No retainer" (both true by offer design).
- **CTA:** "See the pilot". **Focal point:** the headline type itself,
  plain background — pattern interrupt against polished neighbors.
