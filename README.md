# Scroll-Stopping Design

### Your design is pretty. Nobody stops. This skill fixes the second sentence.

An agent skill that teaches Claude Code, Codex, Cursor, Gemini, ChatGPT —
any AI agent that can read Markdown — to design social, ad, and thumbnail
creative the way a performance creative director does: goal first, one
message, psychological trigger, measurable critique, iterate until it
scores. Not "make it pop." Numbers, hex values, contrast ratios, and a
0–100 score with named fixes.

[![License: MIT](https://img.shields.io/badge/License-MIT-FF6A00.svg)](LICENSE)
[![Format: Agent Skill](https://img.shields.io/badge/Format-Agent%20Skill-111111.svg)](SKILL.md)
[![Works with: Claude Code · Codex · Cursor · Gemini · ChatGPT](https://img.shields.io/badge/Works%20with-Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20Cursor%20%C2%B7%20Gemini%20%C2%B7%20ChatGPT-111111.svg)](#install)
[![Python: stdlib + optional Pillow](https://img.shields.io/badge/Scripts-Python%20stdlib%20%2B%20optional%20Pillow-111111.svg)](#the-scripts)

```bash
npx skills add Nobir11/scroll-stopping-design
```

---

## The pain

You post every day. The designs look clean. The reach is flat, the saves
are zero, the ad spend produces clicks from people who never buy.

The problem is rarely effort or taste. It is physics:

- A viewer gives your creative roughly **1.4–2.3 seconds** before the thumb
  decides. System 1 — the fast, pattern-matching brain — makes that call,
  not the part that appreciates your kerning.
- **Cognitive load is the #1 killer.** Six claims, three focal points, and
  a paragraph headline do not read as "informative." They read as work,
  and the feed offers free entertainment one swipe away.
- Pretty blends in. In a feed of polished ads, a plain, high-contrast,
  type-led card is the pattern interrupt. In a feed of raw UGC, polish
  interrupts. There is no universally "good-looking" — there is only
  *different from its neighbors, on purpose*.
- Most AI-generated design fails the same way: a beautiful image with
  garbled text, no hierarchy, no CTA contrast, and no idea what action it
  was supposed to produce.

This skill encodes the decision stack that fixes those failures, and —
critically — a **critique rubric with a hard gate**: every deliverable is
scored, the weakest dimension is named, and the agent iterates until the
score is ≥80 before showing you anything.

## "How is this free?"

Because the expensive part was never the information. It was knowing which
decisions matter, in which order, and how to check them. That stack is
what you are getting:

| What you get | What it replaces |
|---|---|
| Goal-first intake (stop / click / sale / save / share) | Designing first, wondering why it flopped later |
| Layout archetypes with wireframes, best goal, trigger, failure mode | Staring at a blank canvas, copying whatever trended last week |
| Psychological trigger library with an ethics line | Clickbait that burns trust, or safe design that earns nothing |
| Platform specs (sizes, safe zones, text limits) | Cropped headlines and rejected ads |
| 0–100 critique rubric + iterate-to-≥80 loop | "Looks good to me" as a quality bar |
| 4 deterministic Python scripts (score, contrast, palette, render) | Eyeballing contrast, guessing whitespace, hand-building every variant |
| Templates: brief, spec, carousel plan, A/B test plan | Re-inventing the process on every post |
| Worked examples with full specs and score breakdowns | Theory with no shape to copy |

It is MIT licensed. Use it for client work, productize it inside your own
workflow, fork it. If it earns you money, the author link is at the bottom.

## What the skill actually does

1. **Locks the goal before layout.** A save-optimized carousel and a
   sale-optimized ad are different objects. Two equal goals = zero goals.
2. **Writes the hook for the hook window.** 3–8 words, one idea,
   front-loaded, accent word carrying the tension.
3. **Caps the message.** Maximum 3 claims, ideally 1. Everything else is
   cognitive load wearing a nice font.
4. **Builds hierarchy you can measure.** Hook → focal → support → CTA.
   Headline contrast ≥4.5:1. CTA the highest-contrast block on the card.
   Whitespace 30–40%. One focal point.
5. **Picks one trigger and connects it to the product.** Curiosity that
   the landing page does not resolve is banned, along with fake proof,
   fake scarcity, and fake before/after. Triggers amplify truth.
6. **Renders type deterministically.** HTML/CSS, SVG, or PIL — never
   image generation for headlines, prices, or logos. AI imagery is for
   the photographic layer only.
7. **Scores itself and iterates.** Rubric critique plus script checks,
   weakest dimension named, loop until ≥80. Then A/B test one variable.

## The scripts

Stdlib Python; `render_card.py` uses Pillow when available and falls back
to SVG when it is not. All four exit `2` with a clean error on bad input.

```bash
# Score a creative spec 0-100 with per-criterion reasons and fixes
python3 scripts/design_score.py templates/creative-spec.json
# SCORE: 96/100  [Scroll-stopper]  ...  (add --min-score 80 for a CI gate)

# WCAG contrast for any fg/bg pairs
python3 scripts/contrast_check.py "#FF6A00" "#FFFFFF" "#111111" "#FFFFFF"
# #FF6A00 on #FFFFFF = 2.87:1 (fails AA)   #111111 on #FFFFFF = 18.88:1 (AAA)

# Role-based palettes from one brand color, contrast-checked, 60-30-10
python3 scripts/palette.py "#FF6A00"

# Render a spec to a finished card (PNG via PIL, SVG with --svg)
python3 scripts/render_card.py templates/creative-spec.json -o card.png
# Rendered card.png (1080x1350, PNG)
```

That contrast example is the skill in miniature: white text on a popular
brand orange (`#FF6A00`) is only **2.87:1** — it fails every WCAG level —
while near-black text on the same orange is **6.58:1** and passes AA. The
skill catches that before you spend, not after.

## Honest comparison

| | Canva templates | Generic AI image gen | Hiring a designer | This skill |
|---|---|---|---|---|
| Speed to first draft | Fast | Fastest | Days | Minutes, inside your agent |
| Knows your goal (sale vs save) | No — templates are goal-blind | No | Yes, if briefed well | Yes — goal is step zero |
| Hierarchy/contrast checked | Eyeball only | No; text often garbled | By expertise | Measured: ratios, whitespace, claim count |
| Psychological trigger, chosen deliberately | Accidental | Accidental | Sometimes | Always, one per creative, ethics-checked |
| Critique before delivery | None | None | Internal | Scored 0–100, iterate to ≥80, breakdown shown |
| Brand consistency across 30 posts | Manual discipline | Poor | Strong | Spec-driven; same system every render |
| Cost | Subscription | Subscription/credits | Real money, worth it for identity work | Free, MIT |
| Weakness | Everyone's feed looks the same | Unusable text, no CTA logic | Availability, turnaround, brief quality | No taste of its own — it amplifies your message and assets; it cannot invent proof you do not have |

Use a designer for identity. Use Canva when you want to drag boxes
yourself. Use image generation for imagery. Use this skill when an agent
is producing feed creative and you want the output to earn its stop.

## Install

### Any agent (skills CLI)

```bash
npx skills add Nobir11/scroll-stopping-design
```

### Claude Code

```bash
git clone https://github.com/Nobir11/scroll-stopping-design.git
mkdir -p ~/.claude/skills
cp -r scroll-stopping-design ~/.claude/skills/
# or project-scoped: cp -r scroll-stopping-design .claude/skills/
```

Restart the session so the skill is discovered. Details:
[`references/claude-code-guide.md`](references/claude-code-guide.md).

### Codex

Clone the repo into your project (or reference it from the repo root).
Codex reads `AGENTS.md` automatically — this repo's `AGENTS.md` points it
at `SKILL.md`. Reference `SKILL.md` explicitly in the task prompt for
reliability.

### Cursor

Add the skill folder to the project and reference `SKILL.md` from
`.cursor/rules/`, or `@`-mention `SKILL.md` plus the one reference the
task needs in chat/composer.

### Gemini / ChatGPT / anything else

Paste `SKILL.md` as context (Custom GPT instructions, AI Studio system
prompt, or the top of a chat) and attach the single reference the task
needs. Full per-agent routes:
[`references/other-agents-guide.md`](references/other-agents-guide.md).

### Manual (no agent)

The method works on paper: fill [`templates/design-brief.md`](templates/design-brief.md),
write a spec from [`templates/creative-spec.json`](templates/creative-spec.json),
run the scripts, iterate to ≥80.

## 60-second quickstart

```bash
npx skills add Nobir11/scroll-stopping-design
```

Then tell your agent:

> Use the scroll-stopping-design skill. Goal: sale. Platform: Instagram
> feed 1080×1350. Audience: coaches posting daily with zero DMs. Message:
> positioning, not posting. Brand: orange #FF6A00, white, #111111,
> Poppins/Inter. No photo asset. Build 3 variants across different
> archetypes, score each with the rubric, iterate the best to ≥80, and
> show me the score breakdown.

No agent handy? Score and render the bundled example spec:

```bash
git clone https://github.com/Nobir11/scroll-stopping-design.git
cd scroll-stopping-design
python3 scripts/design_score.py templates/creative-spec.json
python3 scripts/render_card.py templates/creative-spec.json -o card.png
```

## How it works

```mermaid
flowchart TD
    A[Goal-first intake<br/>stop / click / sale / save / share] --> B[One message<br/>max 3 claims]
    B --> C[Hook 3-8 words<br/>+ one trigger]
    C --> D[Archetype + hierarchy<br/>hook → focal → support → CTA]
    D --> E[Render deterministically<br/>HTML/CSS · SVG · PIL]
    E --> F{Score ≥ 80?}
    F -- No --> G[Name weakest dimension<br/>apply the fix]
    G --> D
    F -- Yes --> H[Ship + A/B test<br/>one variable]
```

## Repository structure

```
scroll-stopping-design/
├── SKILL.md                        # entry point: decision stack + routing
├── AGENTS.md                       # rules for agents working in this repo
├── references/
│   ├── psychology-triggers.md      # trigger library + ethics line
│   ├── layout-archetypes.md        # wireframes, best goal, failure modes
│   ├── typography.md               # type scale, hook sizing, pairing
│   ├── color-system.md             # palette roles, contrast, 60-30-10
│   ├── platform-specs.md           # sizes, safe zones, text limits
│   ├── ad-creative.md              # paid creative specifics
│   ├── carousel-design.md          # slide-by-slide save engineering
│   ├── thumbnail-and-cover.md      # YouTube thumbnails, reel covers
│   ├── pinterest-patterns.md       # 2:3 pins, text ≤20% of area
│   ├── critique-rubric.md          # the 0-100 scoring rubric
│   ├── claude-code-guide.md        # install + render routes in Claude Code
│   ├── other-agents-guide.md       # Codex, Cursor, Gemini, ChatGPT
│   └── sources.md                  # every claim cited or labeled heuristic
├── scripts/
│   ├── design_score.py             # spec → 0-100 score + fixes
│   ├── contrast_check.py           # WCAG ratios for fg/bg pairs
│   ├── palette.py                  # base hex → role palettes
│   └── render_card.py              # spec → PNG (PIL) or SVG
├── templates/
│   ├── design-brief.md             # intake questions, goal lock first
│   ├── creative-spec.json          # the spec schema, commented
│   ├── carousel-plan.md            # 7-slide save-worthy structure
│   └── ab-test-plan.md             # one variable, decision rules
├── examples/
│   ├── ad-creative-service-offer.md  # fictional consulting ad, 98/100
│   └── instagram-carousel.md         # fictional fintech carousel, 95/100
└── evals/
    └── eval-prompts.md             # pass criteria for skill changes
```

## FAQ

**Does it generate images?**
It directs image generation for the photographic layer only, with negative
space for type. Headlines, prices, and logos are always set
deterministically (HTML/CSS, SVG, PIL) because generated text garbles and
hierarchy cannot be measured in a raster guess.

**Will it write clickbait for me?**
No. Fake proof, fake scarcity, fake before/after, invented statistics,
and curiosity the product does not resolve are banned in the skill itself,
in every agent. Triggers amplify a true message; they never fabricate one.

**My brand is not orange/white/black. Does it still work?**
Yes. The core is brand-agnostic; Nobir's orange `#FF6A00` / white /
`#111111` premium-editorial system ships as one worked option in the
template spec. Brand colors and fonts are inputs, never hard-coded —
`scripts/palette.py` builds a checked system from any base hex.

**What does the score actually measure?**
Structure, not resonance: hook length, claim count, headline and CTA
contrast (real WCAG math), whitespace band, focal-point count,
trigger–goal fit, support hierarchy. A 95 can still flop if the message
is wrong for the audience — that is what the A/B test template is for.
The score stops you shipping broken structure; the market judges the rest.

**Which platforms?**
Instagram, Facebook, Threads, LinkedIn, X, TikTok, Pinterest (2:3
vertical, bold in-image text kept to ≤20% of area, lifestyle over
product-on-white), YouTube thumbnails, and static ads. Specs live in
`references/platform-specs.md` with a verify date, because platforms
change them.

**Do I need Pillow?**
Only for PNG rendering. Everything else is stdlib Python, and
`render_card.py` falls back to SVG automatically when Pillow is missing.

**Can I use it commercially?**
Yes — MIT. Client work included.

## Roadmap

- [ ] HTML/CSS template set mirroring the PIL card layouts
- [ ] Thumbnail-specific scorer (face size, word count, mobile legibility)
- [ ] Batch variant matrix generator (archetype × trigger → spec files)
- [ ] More worked examples: Pinterest pin, YouTube thumbnail, UGC-style ad
- [ ] Platform spec auto-verification notes per quarter

## Contributing

Issues and PRs welcome. House rules (see [`AGENTS.md`](AGENTS.md)): goal
before layout, ethics line is non-negotiable, every statistic cited in
`references/sources.md` or labeled a heuristic, no placeholders, and run
`evals/eval-prompts.md` after any substantive change. New archetypes need
a wireframe, best goal, trigger, and failure mode. Update `CHANGELOG.md`
in the same change.

## Author

Built by **Nobir Hossen** — social media marketing strategist helping
founders, coaches, and service businesses turn attention into trust and
client conversations.

- Website: [nobirhossen.xyz](https://nobirhossen.xyz) ·
  [nobirstrategy.online](https://nobirstrategy.online)
- Threads: [@nobir.smm](https://www.threads.net/@nobir.smm)

If this skill stops one scroll that turns into a client, it did its job.
Star the repo so the next person finds it before their next flat post.

## License

[MIT](LICENSE) © Nobir Hossen
