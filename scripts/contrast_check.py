#!/usr/bin/env python3
"""WCAG contrast checker for foreground/background hex pairs.

Usage:
    python3 contrast_check.py "#FF6A00" "#FFFFFF" "#111111" "#FFFFFF"
    python3 contrast_check.py "#FF6A00:#FFFFFF" "#111111:#FFFFFF" [--json]

Thresholds (WCAG 2.1):
    AA  normal text 4.5:1    AA  large text (>=24px, or 19px bold) 3:1
    AAA normal text 7:1      AAA large text 4.5:1

Feed rule of thumb: headline >= 4.5:1, CTA label >= 4.5:1, and the CTA
block itself should separate from the page background by >= 3:1.

Exit codes: 0 = checked, 2 = bad input. Stdlib only.
"""

import argparse
import json
import sys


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


def normalize(value):
    r, g, b = parse_hex(value)
    return f"#{r:02X}{g:02X}{b:02X}"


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


def verdicts(ratio):
    return {
        "aa_normal": ratio >= 4.5,
        "aa_large": ratio >= 3.0,
        "aaa_normal": ratio >= 7.0,
        "aaa_large": ratio >= 4.5,
    }


def parse_pairs(tokens):
    """Accept 'fg bg fg bg...' or 'fg:bg' tokens; return [(fg, bg), ...]."""
    pairs = []
    pending = None
    for tok in tokens:
        if ":" in tok:
            if pending is not None:
                raise ValueError(f"unpaired foreground color: {pending!r}")
            fg, _, bg = tok.partition(":")
            if not fg or not bg:
                raise ValueError(f"bad pair: {tok!r} (expected FG:BG)")
            pairs.append((fg, bg))
        elif pending is None:
            pending = tok
        else:
            pairs.append((pending, tok))
            pending = None
    if pending is not None:
        raise ValueError(
            f"expected foreground/background pairs, got an unpaired color: {pending!r}")
    if not pairs:
        raise ValueError("no color pairs given")
    return pairs


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="WCAG contrast ratios for fg/bg hex pairs.")
    parser.add_argument("colors", nargs="+",
                        help='pairs: "#FF6A00" "#FFFFFF" ... or "#FF6A00:#FFFFFF"')
    parser.add_argument("--json", action="store_true", help="emit JSON instead of a table")
    args = parser.parse_args(argv)

    try:
        pairs = [(normalize(fg), normalize(bg)) for fg, bg in parse_pairs(args.colors)]
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    results = []
    for fg, bg in pairs:
        ratio = contrast_ratio(fg, bg)
        results.append({"fg": fg, "bg": bg, "ratio": round(ratio, 2), **verdicts(ratio)})

    if args.json:
        print(json.dumps(results, indent=2))
        return 0

    def mark(ok):
        return "PASS" if ok else "fail"

    print(f"{'Foreground':<12}{'Background':<12}{'Ratio':<9}"
          f"{'AA text':<9}{'AA large':<10}{'AAA text':<10}{'AAA large'}")
    print("-" * 72)
    for r in results:
        print(f"{r['fg']:<12}{r['bg']:<12}{r['ratio']:<9.2f}"
              f"{mark(r['aa_normal']):<9}{mark(r['aa_large']):<10}"
              f"{mark(r['aaa_normal']):<10}{mark(r['aaa_large'])}")
    print()
    print("AA text needs 4.5:1, AA large 3:1, AAA text 7:1, AAA large 4.5:1.")
    print("Feed rule: headline and CTA label >= 4.5:1; CTA block vs page bg >= 3:1.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
