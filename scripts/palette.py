#!/usr/bin/env python3
"""Build role-based color palettes from one base hex color.

Usage:
    python3 palette.py "#FF6A00"
    python3 palette.py "#FF6A00" --scheme complementary [--json]

Schemes: complementary, analogous, triadic, split-complementary.
Each scheme is resolved into design roles (bg / surface / text / accent /
cta) with contrast checked, plus 60-30-10 usage guidance:
60% dominant background, 30% secondary/surface, 10% accent + CTA.
The accent stays rare on purpose: rarity is what makes the CTA findable.

Exit codes: 0 = done, 2 = bad input. Stdlib only.
"""

import argparse
import colorsys
import json
import sys

SCHEMES = {
    "complementary": [0, 180],
    "analogous": [-30, 0, 30],
    "triadic": [0, 120, 240],
    "split-complementary": [0, 150, 210],
}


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
    return "#{:02X}{:02X}{:02X}".format(*(max(0, min(255, round(c))) for c in rgb))


def rotate_hue(hex_color, degrees):
    r, g, b = (c / 255.0 for c in parse_hex(hex_color))
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    h = (h + degrees / 360.0) % 1.0
    return to_hex(tuple(c * 255 for c in colorsys.hls_to_rgb(h, l, s)))


def with_lightness(hex_color, lightness, saturation=None):
    r, g, b = (c / 255.0 for c in parse_hex(hex_color))
    h, _l, s = colorsys.rgb_to_hls(r, g, b)
    if saturation is not None:
        s = saturation
    return to_hex(tuple(c * 255 for c in colorsys.hls_to_rgb(h, lightness, s)))


def relative_luminance(rgb):
    def channel(c):
        c = c / 255.0
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (channel(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(fg_hex, bg_hex):
    l1 = relative_luminance(parse_hex(fg_hex))
    l2 = relative_luminance(parse_hex(bg_hex))
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def darken_until(hex_color, against, target=4.5, floor=0.08):
    """Darken a color until it contrasts `target`:1 against `against`."""
    r, g, b = (c / 255.0 for c in parse_hex(hex_color))
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    candidate = hex_color
    while contrast_ratio(candidate, against) < target and l > floor:
        l = max(floor, l - 0.02)
        candidate = to_hex(tuple(c * 255 for c in colorsys.hls_to_rgb(h, l, s)))
    return candidate


def build_scheme(base, name, offsets):
    swatches = [rotate_hue(base, off) for off in offsets]
    accent = base
    # CTA hue: the strongest partner in the scheme (last swatch for
    # complementary/triadic/split; the base itself for analogous, where
    # partners are too close in hue to command attention on their own).
    cta_source = base if name == "analogous" else swatches[-1]

    bg = with_lightness(base, 0.97, saturation=0.35)
    surface = with_lightness(base, 0.92, saturation=0.45)
    # Text: near-black tinted with the base hue, verified AAA on bg.
    text = darken_until(with_lightness(base, 0.10, saturation=0.35), bg, target=7.0)
    # CTA fill darkened until white label text passes AA; if the hue is
    # too light to ever pass (e.g. pure yellow), fall back to dark text.
    cta_bg = darken_until(cta_source, "#FFFFFF", target=4.5)
    if contrast_ratio("#FFFFFF", cta_bg) >= 4.5:
        cta_text = "#FFFFFF"
    else:
        cta_bg = cta_source
        cta_text = text

    return {
        "scheme": name,
        "swatches": swatches,
        "roles": {
            "bg": bg,
            "surface": surface,
            "text": text,
            "accent": accent,
            "cta_bg": cta_bg,
            "cta_text": cta_text,
        },
        "contrast": {
            "text_on_bg": round(contrast_ratio(text, bg), 2),
            "cta_text_on_cta_bg": round(contrast_ratio(cta_text, cta_bg), 2),
            "cta_bg_on_bg": round(contrast_ratio(cta_bg, bg), 2),
            "accent_on_bg": round(contrast_ratio(accent, bg), 2),
        },
    }


ROLE_USAGE = [
    ("bg", "60%", "dominant background; let whitespace live here"),
    ("surface", "30%", "cards, panels, secondary blocks"),
    ("text", "—", "headline + body; must stay >= 4.5:1 on bg"),
    ("accent", "10% shared", "one hook word, rule, or shape; never wallpaper"),
    ("cta_bg", "10% shared", "the button; highest-contrast block on the card"),
    ("cta_text", "—", "button label; >= 4.5:1 on cta_bg"),
]


def main(argv=None):
    parser = argparse.ArgumentParser(description="Role-based palettes from a base hex.")
    parser.add_argument("base", help='base hex color, e.g. "#FF6A00"')
    parser.add_argument("--scheme", choices=sorted(SCHEMES), default=None,
                        help="only print this scheme (default: all four)")
    parser.add_argument("--json", action="store_true", help="emit JSON instead of text")
    args = parser.parse_args(argv)

    try:
        base = to_hex(parse_hex(args.base))
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    names = [args.scheme] if args.scheme else list(SCHEMES)
    schemes = [build_scheme(base, name, SCHEMES[name]) for name in names]

    if args.json:
        print(json.dumps({"base": base, "schemes": schemes}, indent=2))
        return 0

    print(f"Base: {base}")
    for scheme in schemes:
        print()
        print(f"== {scheme['scheme']} ==")
        print(f"  swatches: {'  '.join(scheme['swatches'])}")
        for role, share, note in ROLE_USAGE:
            print(f"  {role:<9} {scheme['roles'][role]}  ({share})  {note}")
        c = scheme["contrast"]
        print(f"  contrast: text/bg {c['text_on_bg']}:1 | cta label {c['cta_text_on_cta_bg']}:1 "
              f"| cta block/bg {c['cta_bg_on_bg']}:1 | accent/bg {c['accent_on_bg']}:1")
        if c["accent_on_bg"] < 3:
            print("  note: accent is decorative at this lightness; do not set small text in it.")
    print()
    print("60-30-10: 60% bg, 30% surface/secondary, 10% accent + CTA combined.")
    print("The 10% stays rare so the eye finds the CTA in under a second.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
