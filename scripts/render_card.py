#!/usr/bin/env python3
"""Render a creative spec JSON to a PNG card (PIL) or SVG fallback.

Usage:
    python3 render_card.py spec.json [-o out.png] [--width 1080] [--height 1350]
    python3 render_card.py spec.json --svg [-o out.svg]

Layout (premium editorial, hierarchy hook -> support -> CTA):
    eyebrow (small caps, accent) + accent rule
    headline, huge bold, auto-fitted and wrapped; `accent_word` in the
        spec colors one word with the accent
    subhead, one quiet supporting line
    up to 3 claim chips (outline pills)
    CTA pill, highest-contrast block on the card
    brand footer with divider (brand.name left, brand.handle right)
    a soft accent ring bleeds off the top-right corner as the single
        decorative focal shape; whitespace does the rest

Colors come from the spec (colors.bg/headline/accent/cta_bg/cta_text);
fallbacks are neutral, never a hard-coded brand. If PIL is unavailable,
or --svg is passed, or the output ends in .svg, an equivalent SVG is
written instead. Fonts: $SSD_FONT_BOLD/$SSD_FONT_REGULAR override, then
Poppins/Inter/Noto Sans/DejaVu Sans/Liberation Sans if present.

Exit codes: 0 = rendered, 2 = bad input. PIL only; everything else stdlib.
"""

import argparse
import json
import os
import sys
import xml.sax.saxutils as saxutils

DEFAULT_WIDTH, DEFAULT_HEIGHT = 1080, 1350  # 4:5, the feed workhorse

BOLD_FONT_CANDIDATES = [
    os.environ.get("SSD_FONT_BOLD", ""),
    os.path.expanduser("~/.fonts/Poppins-ExtraBold.ttf"),
    os.path.expanduser("~/.fonts/Poppins-Bold.ttf"),
    os.path.expanduser("~/.fonts/Inter-Bold.ttf"),
    "/usr/share/fonts/truetype/noto/NotoSans-ExtraBold.ttf",
    "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
]
REGULAR_FONT_CANDIDATES = [
    os.environ.get("SSD_FONT_REGULAR", ""),
    os.path.expanduser("~/.fonts/Inter-Regular.ttf"),
    "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
]


def parse_hex(value):
    if not isinstance(value, str):
        raise ValueError(f"not a hex string: {value!r}")
    h = value.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6:
        raise ValueError(f"bad hex color: {value!r} (expected #RGB or #RRGGBB)")
    try:
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    except ValueError:
        raise ValueError(f"bad hex color: {value!r}") from None


def to_hex(rgb):
    return "#{:02X}{:02X}{:02X}".format(*rgb)


def blend(fg, bg, fg_weight):
    return tuple(round(f * fg_weight + b * (1 - fg_weight)) for f, b in zip(fg, bg))


def spec_colors(spec):
    colors = spec.get("colors") or {}
    bg = parse_hex(colors.get("bg", "#FFFFFF"))
    headline = parse_hex(colors.get("headline", "#111111"))
    accent = parse_hex(colors.get("accent") or colors.get("cta_bg") or "#111111")
    cta_bg = parse_hex(colors.get("cta_bg") or colors.get("accent") or "#111111")
    cta_text = parse_hex(colors.get("cta_text", "#FFFFFF"))
    subhead = (parse_hex(colors["subhead"]) if colors.get("subhead")
               else blend(headline, bg, 0.62))
    return {"bg": bg, "headline": headline, "accent": accent,
            "cta_bg": cta_bg, "cta_text": cta_text, "subhead": subhead}


def find_font(candidates):
    for path in candidates:
        if path and os.path.isfile(path):
            return path
    return None


# ---------------------------------------------------------------- PNG path

def wrap_text(draw, text, font, max_width):
    words, lines, current = text.split(), [], ""
    for word in words:
        trial = f"{current} {word}".strip()
        if draw.textlength(trial, font=font) <= max_width or not current:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def render_png(spec, out_path, width, height):
    from PIL import Image, ImageDraw, ImageFont

    colors = spec_colors(spec)
    scale = width / DEFAULT_WIDTH
    margin = round(96 * scale)
    content_w = width - 2 * margin

    bold_path = find_font(BOLD_FONT_CANDIDATES)
    regular_path = find_font(REGULAR_FONT_CANDIDATES)

    def font(path, size):
        size = max(10, round(size * scale))
        if path:
            return ImageFont.truetype(path, size)
        return ImageFont.load_default()

    img = Image.new("RGB", (width, height), colors["bg"])
    overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    # Single decorative focal shape: soft accent ring bleeding off-corner.
    ring_r = round(340 * scale)
    cx, cy = width - round(60 * scale), round(40 * scale)
    od.ellipse([cx - ring_r, cy - ring_r, cx + ring_r, cy + ring_r],
               outline=colors["accent"] + (46,), width=max(2, round(26 * scale)))
    dot_r = max(2, round(7 * scale))
    for row in range(3):
        for col in range(6):
            x = width - margin - round(170 * scale) + col * round(34 * scale)
            y = height - round(300 * scale) + row * round(34 * scale)
            od.ellipse([x - dot_r, y - dot_r, x + dot_r, y + dot_r],
                       fill=colors["accent"] + (70,))
    img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
    draw = ImageDraw.Draw(img)

    y = round(120 * scale)
    eyebrow = (spec.get("eyebrow") or "").strip()
    if eyebrow:
        draw.rectangle([margin, y + round(6 * scale),
                        margin + round(56 * scale), y + round(14 * scale)],
                       fill=colors["accent"])
        draw.text((margin + round(76 * scale), y), eyebrow.upper(),
                  font=font(bold_path, 30), fill=colors["accent"])
        y += round(84 * scale)

    headline = (spec.get("headline") or "").strip()
    if not headline:
        raise ValueError("spec.headline is required to render a card")
    accent_word = (spec.get("accent_word") or "").strip().lower().strip(".,!?")

    # Auto-fit: largest size whose wrapped block fits the hook zone.
    headline_font, lines, line_h = None, [], 0
    for size in range(132, 52, -4):
        candidate = font(bold_path, size)
        wrapped = wrap_text(draw, headline, candidate, content_w)
        lh = round(size * scale * 1.14)
        if lh * len(wrapped) <= height * 0.42 or size == 56:
            headline_font, lines, line_h = candidate, wrapped, lh
            break
    space_w = draw.textlength(" ", font=headline_font)
    for line in lines:
        x = margin
        for word in line.split():
            color = (colors["accent"]
                     if accent_word and word.lower().strip(".,!?") == accent_word
                     else colors["headline"])
            draw.text((x, y), word, font=headline_font, fill=color)
            x += draw.textlength(word, font=headline_font) + space_w
        y += line_h
    y += round(36 * scale)
    draw.rectangle([margin, y, margin + round(120 * scale), y + round(10 * scale)],
                   fill=colors["accent"])
    y += round(52 * scale)

    subhead = (spec.get("subhead") or "").strip()
    if subhead:
        sub_font = font(regular_path, 42)
        for line in wrap_text(draw, subhead, sub_font, round(content_w * 0.92)):
            draw.text((margin, y), line, font=sub_font, fill=colors["subhead"])
            y += round(42 * scale * 1.32)
        y += round(30 * scale)

    claims = [str(c).strip() for c in (spec.get("claims") or []) if str(c).strip()][:3]
    if claims and spec.get("show_claims", True):
        chip_font = font(bold_path, 30)
        pad_x, chip_h, gap = round(30 * scale), round(64 * scale), round(18 * scale)
        x = margin
        for claim in claims:
            chip_w = round(draw.textlength(claim, font=chip_font)) + 2 * pad_x
            if x + chip_w > width - margin and x > margin:
                x = margin
                y += chip_h + gap
            draw.rounded_rectangle([x, y, x + chip_w, y + chip_h],
                                   radius=chip_h // 2, outline=colors["accent"],
                                   width=max(2, round(3 * scale)))
            draw.text((x + pad_x, y + (chip_h - round(36 * scale)) // 2), claim,
                      font=chip_font, fill=colors["headline"])
            x += chip_w + gap
        y += chip_h + round(56 * scale)

    cta = (spec.get("cta") or "").strip()
    footer_y = height - round(118 * scale)
    if cta:
        cta_font = font(bold_path, 40)
        pad_x, cta_h = round(52 * scale), round(96 * scale)
        cta_w = round(draw.textlength(cta, font=cta_font)) + 2 * pad_x
        cta_y = min(y, footer_y - cta_h - round(64 * scale))
        draw.rounded_rectangle([margin, cta_y, margin + cta_w, cta_y + cta_h],
                               radius=cta_h // 2, fill=colors["cta_bg"])
        draw.text((margin + pad_x, cta_y + (cta_h - round(48 * scale)) // 2), cta,
                  font=cta_font, fill=colors["cta_text"])

    brand = spec.get("brand") or {}
    name, handle = (brand.get("name") or "").strip(), (brand.get("handle") or "").strip()
    if name or handle:
        divider = blend(colors["headline"], colors["bg"], 0.16)
        draw.line([margin, footer_y - round(34 * scale),
                   width - margin, footer_y - round(34 * scale)],
                  fill=divider, width=max(1, round(2 * scale)))
        foot_font = font(bold_path, 30)
        if name:
            draw.text((margin, footer_y), name, font=foot_font, fill=colors["headline"])
        if handle:
            hw = draw.textlength(handle, font=foot_font)
            draw.text((width - margin - hw, footer_y), handle,
                      font=foot_font, fill=colors["subhead"])

    img.save(out_path, "PNG")
    return out_path


# ---------------------------------------------------------------- SVG path

def wrap_estimate(text, font_size, max_width, char_factor=0.54):
    max_chars = max(4, int(max_width / (font_size * char_factor)))
    words, lines, current = text.split(), [], ""
    for word in words:
        trial = f"{current} {word}".strip()
        if len(trial) <= max_chars or not current:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def render_svg(spec, out_path, width, height):
    colors = {k: to_hex(v) for k, v in spec_colors(spec).items()}
    scale = width / DEFAULT_WIDTH
    margin = round(96 * scale)
    content_w = width - 2 * margin
    esc = saxutils.escape
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}">',
        f'<rect width="{width}" height="{height}" fill="{colors["bg"]}"/>',
        f'<circle cx="{width - round(60 * scale)}" cy="{round(40 * scale)}" '
        f'r="{round(340 * scale)}" fill="none" stroke="{colors["accent"]}" '
        f'stroke-opacity="0.18" stroke-width="{round(26 * scale)}"/>',
    ]
    font_stack = "Poppins, Inter, 'Noto Sans', 'DejaVu Sans', sans-serif"
    y = round(120 * scale)

    eyebrow = (spec.get("eyebrow") or "").strip()
    if eyebrow:
        parts.append(f'<rect x="{margin}" y="{y + round(6 * scale)}" '
                     f'width="{round(56 * scale)}" height="{round(8 * scale)}" '
                     f'fill="{colors["accent"]}"/>')
        parts.append(f'<text x="{margin + round(76 * scale)}" y="{y + round(30 * scale)}" '
                     f'font-family="{font_stack}" font-size="{round(30 * scale)}" '
                     f'font-weight="700" letter-spacing="3" fill="{colors["accent"]}">'
                     f'{esc(eyebrow.upper())}</text>')
        y += round(84 * scale)

    headline = (spec.get("headline") or "").strip()
    if not headline:
        raise ValueError("spec.headline is required to render a card")
    accent_word = (spec.get("accent_word") or "").strip().lower().strip(".,!?")
    size = 124
    while size > 56:
        lines = wrap_estimate(headline, size * scale, content_w)
        if len(lines) * size * scale * 1.14 <= height * 0.42:
            break
        size -= 4
    lines = wrap_estimate(headline, size * scale, content_w)
    line_h = size * scale * 1.14
    for line in lines:
        tspans = []
        for word in line.split():
            fill = (colors["accent"]
                    if accent_word and word.lower().strip(".,!?") == accent_word
                    else colors["headline"])
            tspans.append(f'<tspan fill="{fill}">{esc(word)}</tspan>')
        parts.append(f'<text x="{margin}" y="{round(y + size * scale * 0.92)}" '
                     f'font-family="{font_stack}" font-size="{round(size * scale)}" '
                     f'font-weight="800">{" ".join(tspans)}</text>')
        y += line_h
    y += round(36 * scale)
    parts.append(f'<rect x="{margin}" y="{round(y)}" width="{round(120 * scale)}" '
                 f'height="{round(10 * scale)}" fill="{colors["accent"]}"/>')
    y += round(52 * scale)

    subhead = (spec.get("subhead") or "").strip()
    if subhead:
        for line in wrap_estimate(subhead, 42 * scale, content_w * 0.92, 0.50):
            parts.append(f'<text x="{margin}" y="{round(y + 42 * scale * 0.92)}" '
                         f'font-family="{font_stack}" font-size="{round(42 * scale)}" '
                         f'fill="{colors["subhead"]}">{esc(line)}</text>')
            y += 42 * scale * 1.32
        y += round(30 * scale)

    claims = [str(c).strip() for c in (spec.get("claims") or []) if str(c).strip()][:3]
    if claims and spec.get("show_claims", True):
        chip_h, gap, x = round(64 * scale), round(18 * scale), margin
        for claim in claims:
            chip_w = round(len(claim) * 30 * scale * 0.56) + round(60 * scale)
            if x + chip_w > width - margin and x > margin:
                x = margin
                y += chip_h + gap
            parts.append(f'<rect x="{x}" y="{round(y)}" width="{chip_w}" height="{chip_h}" '
                         f'rx="{chip_h // 2}" fill="none" stroke="{colors["accent"]}" '
                         f'stroke-width="{max(2, round(3 * scale))}"/>')
            parts.append(f'<text x="{x + round(30 * scale)}" '
                         f'y="{round(y + chip_h / 2 + 11 * scale)}" '
                         f'font-family="{font_stack}" font-size="{round(30 * scale)}" '
                         f'font-weight="700" fill="{colors["headline"]}">{esc(claim)}</text>')
            x += chip_w + gap
        y += chip_h + round(56 * scale)

    footer_y = height - round(118 * scale)
    cta = (spec.get("cta") or "").strip()
    if cta:
        cta_h = round(96 * scale)
        cta_w = round(len(cta) * 40 * scale * 0.56) + round(104 * scale)
        cta_y = min(y, footer_y - cta_h - round(64 * scale))
        parts.append(f'<rect x="{margin}" y="{round(cta_y)}" width="{cta_w}" '
                     f'height="{cta_h}" rx="{cta_h // 2}" fill="{colors["cta_bg"]}"/>')
        parts.append(f'<text x="{margin + round(52 * scale)}" '
                     f'y="{round(cta_y + cta_h / 2 + 14 * scale)}" '
                     f'font-family="{font_stack}" font-size="{round(40 * scale)}" '
                     f'font-weight="700" fill="{colors["cta_text"]}">{esc(cta)}</text>')

    brand = spec.get("brand") or {}
    name, handle = (brand.get("name") or "").strip(), (brand.get("handle") or "").strip()
    if name or handle:
        parts.append(f'<line x1="{margin}" y1="{footer_y - round(34 * scale)}" '
                     f'x2="{width - margin}" y2="{footer_y - round(34 * scale)}" '
                     f'stroke="{colors["headline"]}" stroke-opacity="0.16" stroke-width="2"/>')
        if name:
            parts.append(f'<text x="{margin}" y="{footer_y + round(28 * scale)}" '
                         f'font-family="{font_stack}" font-size="{round(30 * scale)}" '
                         f'font-weight="700" fill="{colors["headline"]}">{esc(name)}</text>')
        if handle:
            parts.append(f'<text x="{width - margin}" y="{footer_y + round(28 * scale)}" '
                         f'text-anchor="end" font-family="{font_stack}" '
                         f'font-size="{round(30 * scale)}" font-weight="700" '
                         f'fill="{colors["subhead"]}">{esc(handle)}</text>')
    parts.append("</svg>")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(parts) + "\n")
    return out_path


def main(argv=None):
    parser = argparse.ArgumentParser(description="Render a creative spec to PNG or SVG.")
    parser.add_argument("spec", help="path to creative-spec JSON")
    parser.add_argument("-o", "--output", default=None,
                        help="output path (default: spec name with .png/.svg)")
    parser.add_argument("--svg", action="store_true", help="write SVG instead of PNG")
    parser.add_argument("--width", type=int, default=None, help="canvas width px")
    parser.add_argument("--height", type=int, default=None, help="canvas height px")
    args = parser.parse_args(argv)

    try:
        with open(args.spec, "r", encoding="utf-8") as fh:
            spec = json.load(fh)
    except FileNotFoundError:
        print(f"error: spec file not found: {args.spec}", file=sys.stderr)
        return 2
    except json.JSONDecodeError as exc:
        print(f"error: invalid JSON in {args.spec}: {exc}", file=sys.stderr)
        return 2
    if not isinstance(spec, dict):
        print("error: spec must be a JSON object", file=sys.stderr)
        return 2

    width = args.width or int(spec.get("width") or DEFAULT_WIDTH)
    height = args.height or int(spec.get("height") or DEFAULT_HEIGHT)
    if width < 200 or height < 200:
        print("error: width/height must be at least 200px", file=sys.stderr)
        return 2

    want_svg = args.svg or (args.output or "").lower().endswith(".svg")
    if not want_svg:
        try:
            import PIL  # noqa: F401
        except ImportError:
            print("warning: PIL not available; falling back to SVG output",
                  file=sys.stderr)
            want_svg = True

    base = os.path.splitext(os.path.basename(args.spec))[0]
    output = args.output or f"{base}.{'svg' if want_svg else 'png'}"
    if want_svg and output.lower().endswith(".png"):
        output = output[:-4] + ".svg"

    try:
        if want_svg:
            render_svg(spec, output, width, height)
        else:
            render_png(spec, output, width, height)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    except OSError as exc:
        print(f"error: cannot write {output}: {exc}", file=sys.stderr)
        return 2

    print(f"Rendered {output} ({width}x{height}, {'SVG' if want_svg else 'PNG'})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
