# AGENTS.md — scroll-stopping-design

Instructions for any AI agent (Claude Code, Codex, Cursor, Gemini, ChatGPT, Muse) working in or with this skill repository.

## What this repo is

A portable agent skill by Nobir Hossen that teaches an AI agent to design, produce, and critique scroll-stopping social/ad/thumbnail creative: goal-first intake, a design decision stack, layout archetypes, psychological triggers, platform specs, and a 0–100 critique rubric with an iterate-until-≥80 loop.

## Layout

- `SKILL.md` — entry point. Read this first, always. Frontmatter `name`/`description` drive skill triggering; keep description ≤ 1024 characters.
- `references/` — deep material, loaded on demand via the routing table at the end of `SKILL.md`. Do not load all references by default.
- `scripts/` — deterministic helpers (e.g. `design_score.py` for measurable checks). Run them; do not reimplement their checks in prose.
- `templates/` — starter HTML/CSS/SVG/PIL templates. Copy and adapt; never edit a template in place for a one-off job.
- `examples/` — worked examples. Match their output shape when producing new work.
- `evals/eval-prompts.md` — evaluation prompts and pass criteria. Run these after any substantive change to `SKILL.md` or references.

## Working rules

1. **Goal before layout.** No design work starts until the goal (stop / click / sale / save / share), platform, audience, and one message are locked. See SKILL.md Step 0.
2. **Ethics line.** No fake proof, fake scarcity, fake before/after, invented statistics, or deceptive claims — in examples, templates, or generated creative. Triggers amplify truth. Any statistic must be cited in `references/sources.md` or labeled a heuristic.
3. **Text-heavy creative is never pure image generation.** Generate imagery if needed; set type deterministically (HTML/CSS, SVG, or PIL).
4. **Critique before delivery.** Score every deliverable with `references/critique-rubric.md`; iterate until ≥ 80; report the breakdown and weakest dimension.
5. **Specific numbers over adjectives.** Sizes in px, hex values, contrast ratios, percentages. "Make it pop" is not an instruction this repo accepts or emits.
6. **Brand-agnostic core.** Nobir's orange/white/black editorial system appears as one worked option, never as a hard-coded default in templates or scripts. Brand constants are inputs.
7. **Platform specs decay.** `references/platform-specs.md` carries a verify note with a date. When you verify a spec against a platform's current docs, update the date in the same change.
8. **No placeholders.** No TODO, lorem ipsum, or stub sections in shipped files. If something is unknown, say what is unknown and how to verify it.

## Editing this repo

- Keep `SKILL.md` lean: decision rules and routing live there; depth lives in `references/`. If SKILL.md grows past ~400 lines, move material down.
- Every new archetype needs: ASCII wireframe, best goal, trigger, failure mode (match `references/layout-archetypes.md` format).
- Every new claim needs a source entry in `references/sources.md` or an explicit "heuristic" label.
- Update `CHANGELOG.md` in the same change as any user-visible edit. Semantic versioning: major = workflow change, minor = new archetype/reference, patch = fixes/spec updates.
- After edits, run the eval prompts in `evals/eval-prompts.md` mentally or literally and note results in the PR/commit message.

## Invocation (any agent)

> Use the scroll-stopping-design skill. Goal: [stop/click/sale/save/share]. Platform: [ ]. Audience: [ ]. Message: [ ]. Brand: [colors/fonts or none]. Assets: [ ]. Design it, score it with the rubric, iterate to ≥80, and show me the score breakdown.

Per-agent install paths and render tooling: `references/claude-code-guide.md` and `references/other-agents-guide.md`.
