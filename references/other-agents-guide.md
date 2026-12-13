# Using This Skill in Other Agents

This skill is plain Markdown plus optional scripts, so it ports anywhere an agent can read files or accept pasted context. The method (goal-first intake → decision stack → archetype → critique ≥80) is agent-agnostic; only install path and render tooling differ.

## Universal invocation prompt

> Follow the scroll-stopping-design skill (SKILL.md and its references). Goal: [stop/click/sale/save/share]. Platform/format: [ ]. Audience: [exactly who]. One message: [ ]. Proof available: [real proof or none]. Brand: [colors/fonts/handle or none]. Assets: [photo/product/none]. Feed context: [what surrounding content looks like]. Produce 3 variants across different archetypes, score each with references/critique-rubric.md, iterate the best to ≥80, and report the score breakdown. No fake proof, scarcity, or before/after.

## Codex (OpenAI)

- **Install:** place the folder where Codex reads agent instructions for the repo (e.g. `AGENTS.md` at repo root pointing to this skill, or a `skills/` directory in the project). Codex reads `AGENTS.md` files automatically — this repo's `AGENTS.md` is written for that. Reference `SKILL.md` explicitly in the task prompt for reliability.
- **Render:** shell access means HTML/CSS + headless browser, PIL scripts, and SVG all work as in the Claude Code guide. Verify browser/Pillow/font availability in the sandbox before promising a route; sandboxes often lack fonts — bundle or download open fonts (Inter, Poppins, Hind Siliguri are OFL) or fall back to available grotesques and state the substitution.
- **Tip:** ask Codex to run `scripts/design_score.py` (when present) and paste its output into the critique, so measurable checks are not eyeballed.

## Cursor

- **Install:** add the skill folder to the project and reference it from `.cursor/rules/` (a rule file pointing at `SKILL.md` with the trigger conditions), or `@`-mention `SKILL.md` plus the needed reference in chat/composer for one-off work.
- **Render:** Cursor edits files; rendering happens via its terminal (same routes as above) or by previewing HTML in a browser. For design iteration, HTML/CSS templates in `templates/` are the fastest loop: edit variables, refresh preview, screenshot at canvas size.
- **Tip:** keep one reference loaded per task (e.g. `layout-archetypes.md` for structure, `critique-rubric.md` for scoring). Loading all references wastes context and blurs decisions.

## Gemini (CLI / AI Studio / app)

- **Install:** Gemini CLI reads `GEMINI.md` context files — point it at this skill's `SKILL.md`, or paste `SKILL.md` + one reference into AI Studio as system/context. In the Gemini app, paste the universal invocation prompt plus `SKILL.md` content.
- **Render:** Gemini can generate images (Imagen) — use it **only for the photographic/illustrative layer** with negative space for type, then set type deterministically elsewhere (HTML/CSS, Canva, PIL). Generated text in headlines/prices/logos garbles; reject any output with malformed letters. Gemini CLI with shell access can run the PIL/HTML routes directly.
- **Tip:** Gemini is strong at variant brainstorming (archetype × trigger matrix). Generate the matrix there, render deterministically.

## ChatGPT

- **Install:** no native skill folders in the standard app. Options: (1) paste `SKILL.md` into a Custom GPT's instructions and upload `references/` as knowledge files; (2) paste `SKILL.md` at the start of a chat and attach the one reference the task needs; (3) in Codex-style environments, use the Codex route above.
- **Render:** ChatGPT image generation follows the same rule — imagery layer only, never final text. With code interpreter/advanced data analysis, it can run PIL to composite type over generated imagery and check contrast programmatically; ask for the rendered file plus the rubric breakdown.
- **Tip:** Custom GPT knowledge retrieval is fuzzy; keep the routing table from `SKILL.md` in the instructions so it asks for/loads the right reference instead of improvising specs. Platform sizes especially must come from `platform-specs.md`, not memory.

## Portability rules (all agents)

1. `SKILL.md` first, one reference at a time, via the routing table.
2. Deterministic type, always. Image-gen for imagery only.
3. Score with the rubric, iterate to ≥80, report weakest dimension.
4. Ethics line travels with the skill: no fake proof/scarcity/before-after in any agent's output.
5. If the agent cannot render, it must deliver a build-ready spec (canvas, grid, exact copy, hex, px sizes) — not a vague description.
