# Using This Skill in Claude Code

## Install

Claude Code loads skills from a skills directory; each skill is a folder containing `SKILL.md`.

```bash
# Personal (all projects)
mkdir -p ~/.claude/skills
cp -r scroll-stopping-design ~/.claude/skills/

# Or project-scoped (shared with the repo)
mkdir -p .claude/skills
cp -r scroll-stopping-design .claude/skills/
```

Alternatively clone the repo and symlink the folder into either location so `git pull` updates the skill. Restart the session (or start a new one) after installing so the skill is discovered. Verify by asking: "What skills do you have for designing social media creative?" — `scroll-stopping-design` should be named from its frontmatter description.

## Invocation

Claude Code triggers the skill from the `description` in `SKILL.md` frontmatter when a request matches (feed creative, carousel, thumbnail, pin, ad, critique). Explicit invocation is more reliable for production work:

> Use the scroll-stopping-design skill. Goal: sale. Platform: Instagram feed 1080×1350. Audience: coaches posting daily with zero DMs. Message: positioning, not posting. Brand: orange #FF6A00, white, #111111, Poppins/Inter. No photo asset. Build 3 variants across different archetypes, score each with the rubric, iterate the best to ≥80.

For critique only:

> Use scroll-stopping-design to critique this image against the rubric. Name the feed context first, score all six dimensions, and give me the single highest-leverage fix.

## Render tooling in Claude Code

Claude Code has shell + file access, so all deterministic routes are available:

1. **HTML/CSS → render (default):** write a self-contained HTML file with CSS variables for brand constants, then screenshot at exact canvas size with a headless browser if available (e.g. Playwright/Chromium: set viewport to canvas size, `deviceScaleFactor: 2`, screenshot the element). Check availability first (`which chromium chromium-browser google-chrome; python3 -c "import playwright"`) and fall back gracefully.
2. **PIL scripts:** `python3 scripts/...` helpers from this skill for batch variants, contrast checks (`scripts/design_score.py`), and data-driven graphics. Requires Pillow; fonts must be installed or bundled — verify with `fc-list` before assuming Poppins/Inter/Hind Siliguri exist.
3. **SVG:** hand-author for diagrams/charts; convert to PNG via the headless browser or `rsvg-convert`/`inkscape` if present.
4. **Image generation:** Claude Code does not generate images natively. If an image-gen tool/MCP is connected, use it only for the photographic layer with negative space for type; composite type via routes 1–2. Never ask it to render headline/price/logo text.

Always verify output: open/inspect the rendered file, check dimensions (`file` or PIL), run the squint test by downscaling, and confirm spelling character by character.

## Workflow tips

- Keep brand constants in a small `brand.md` or CSS variables file in the project; reference it in prompts so variants stay on-system.
- Ask for the score breakdown in the same message as the deliverable; reject deliveries without it.
- For batches (e.g. 9 posts/week), have Claude Code generate a variant matrix first (archetype × trigger), approve the matrix, then render. Rendering before approval wastes cycles.
- Commit templates you adapt into the project, not back into the skill, unless the improvement is generic — then update the skill and its CHANGELOG.
