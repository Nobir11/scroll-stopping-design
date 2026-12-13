#!/usr/bin/env python3
"""Score a social/ad creative spec 0-100 against scroll-stopping heuristics.

Usage:
    python3 design_score.py spec.json [--json] [--min-score 70]

The spec is a JSON object (see templates/creative-spec.json):
    goal            sale | click | lead | save | share | follow | awareness
    headline        the hook, read in the first ~1.4-2.3 seconds
    subhead         one supporting line (optional but scored)
    cta             call to action text (required for sale/click/lead)
    claims          list of claims the creative makes (max 3, ideally 1)
    colors          {bg, headline, accent, cta_bg, cta_text} as hex
    whitespace_pct  estimated empty area, 30-40 is the sweet spot
    focal_points    how many things compete for first attention (1 wins)
    trigger         psychological trigger used (see TRIGGERS below)
    platform        instagram | facebook | threads | linkedin | pinterest | x | tiktok | ad

Exit codes: 0 = scored, 1 = below --min-score, 2 = bad input.
Stdlib only.
"""

import argparse
import json
import sys

# Triggers this skill endorses, and which goals each one serves well.
TRIGGER_GOAL_FIT = {
    "curiosity": {"click", "sale", "lead", "save", "follow"},
    "pattern-interrupt": {"click", "share", "awareness"},
    "specificity": {"sale", "lead", "click", "save", "follow"},
    "loss-aversion": {"sale", "lead", "click"},
    "social-proof": {"sale", "lead", "follow", "share"},
    "identity": {"share", "follow", "save", "sale", "awareness"},
    "contrast": {"click", "save", "share", "sale", "awareness"},
    "novelty": {"click", "share", "awareness"},
    "honest-urgency": {"sale", "lead", "click"},
}
# Triggers that are never acceptable, however well they convert.
BANNED_TRIGGERS = {
    "fake-scarcity", "fake-proof", "fake-before-after",
    "unconnected-clickbait", "fake-urgency", "invented-results",
}
CTA_REQUIRED_GOALS = {"sale", "click", "lead"}


def parse_hex(value):
    """Return (r, g, b) 0-255 for '#RGB'/'#RRGGBB', else raise ValueError."""
    if not isinstance(value, str):
        raise ValueError(f"not a hex string: {value!r}")
    h = value.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6:
        raise ValueError(f"bad hex color: {value!r}")
    try:
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    except ValueError:
        raise ValueError(f"bad hex color: {value!r}") from None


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


class Criterion:
    def __init__(self, name, max_points):
        self.name = name
        self.max_points = max_points
        self.points = 0.0
        self.reasons = []
        self.fixes = []

    def add(self, points, reason):
        self.points += points
        self.reasons.append(reason)

    def fix(self, text):
        self.fixes.append(text)

    def as_dict(self):
        return {
            "criterion": self.name,
            "points": round(self.points, 1),
            "max": self.max_points,
            "reasons": self.reasons,
            "fixes": self.fixes,
        }


def score_headline(spec):
    c = Criterion("Headline hook length", 15)
    headline = (spec.get("headline") or "").strip()
    if not headline:
        c.fix("Add a headline. No hook, no stop: the first 1.4-2.3s decide everything.")
        return c
    words = spec.get("headline_words") or len(headline.split())
    noun = "word" if words == 1 else "words"
    if 3 <= words <= 8:
        c.add(15, f"{words} {noun}: readable inside the hook window.")
    elif words in (1, 2, 9, 10):
        c.add(11, f"{words} {noun}: workable, but 3-8 words reads faster at feed speed.")
        c.fix("Tighten the headline toward 3-8 words; move detail into the subhead.")
    elif 11 <= words <= 13:
        c.add(6, f"{words} words: too long to land before the thumb moves on.")
        c.fix("Cut the headline to one sharp line (3-8 words); the subhead carries the rest.")
    else:
        c.add(2, f"{words} words: a paragraph, not a hook. Cognitive load kills the stop.")
        c.fix("Rewrite as a 3-8 word hook. One idea, front-loaded.")
    return c


def score_claims(spec):
    c = Criterion("One message (claim count)", 15)
    claims = spec.get("claims")
    if claims is None:
        c.fix("Declare `claims` in the spec so the message count can be checked.")
        return c
    n = len(claims)
    if n == 1:
        c.add(15, "1 claim: one message, zero competition.")
    elif n == 2:
        c.add(13, "2 claims: still focused.")
    elif n == 3:
        c.add(10, "3 claims: the ceiling. Make sure one clearly leads.")
        c.fix("Consider dropping to 1-2 claims; the weakest claim dilutes the strongest.")
    elif n == 0:
        c.add(5, "0 claims: nothing concrete to believe or remember.")
        c.fix("Add one specific, true claim (a number, a timeframe, a named outcome).")
    elif n in (4, 5):
        c.add(4, f"{n} claims: the eye cannot rank them, so it reads none of them.")
        c.fix("Cut to a maximum of 3 claims, ideally 1. Save the rest for the landing page.")
    else:
        c.add(0, f"{n} claims: a brochure squeezed into a feed slot.")
        c.fix("Cut to 1 claim. Everything else is cognitive load.")
    return c


def score_headline_contrast(spec):
    c = Criterion("Headline contrast", 15)
    colors = spec.get("colors") or {}
    fg, bg = colors.get("headline"), colors.get("bg")
    if not fg or not bg:
        c.fix("Set colors.headline and colors.bg so contrast can be verified.")
        return c
    ratio = contrast_ratio(fg, bg)  # ValueError propagates to caller
    if ratio >= 7:
        c.add(15, f"{fg} on {bg} = {ratio:.2f}:1 (WCAG AAA). Instant legibility.")
    elif ratio >= 4.5:
        c.add(12, f"{fg} on {bg} = {ratio:.2f}:1 (WCAG AA). Legible at feed size.")
    elif ratio >= 3:
        c.add(8, f"{fg} on {bg} = {ratio:.2f}:1. Passes AA for large text only; risky on small screens in sunlight.")
        c.fix("Darken the headline or lighten the background to reach 4.5:1 or better.")
    elif ratio >= 2:
        c.add(4, f"{fg} on {bg} = {ratio:.2f}:1. The hook is fighting the background.")
        c.fix("Raise headline contrast to at least 4.5:1; the hook must win against the feed, not blend in.")
    else:
        c.add(0, f"{fg} on {bg} = {ratio:.2f}:1. Effectively invisible at scroll speed.")
        c.fix("Rebuild the palette: headline vs background needs 4.5:1 minimum, 7:1 ideal.")
    return c


def score_cta(spec):
    c = Criterion("CTA presence + contrast", 15)
    goal = (spec.get("goal") or "").strip().lower()
    cta = (spec.get("cta") or "").strip()
    colors = spec.get("colors") or {}

    if not cta:
        if goal in CTA_REQUIRED_GOALS:
            c.fix(f"Goal is '{goal}' but there is no CTA. Attention with nowhere to go is wasted spend.")
        else:
            c.add(9, f"No CTA. Acceptable for a '{goal or 'unspecified'}' goal, but a soft prompt ('Save this') usually lifts the action.")
            c.fix("Consider a soft CTA matched to the goal, e.g. 'Save this for later'.")
        return c

    c.add(5, f"CTA present: \"{cta}\".")
    cta_bg, cta_text, bg = colors.get("cta_bg"), colors.get("cta_text"), colors.get("bg")
    if cta_bg and cta_text:
        ratio = contrast_ratio(cta_text, cta_bg)
        if ratio >= 4.5:
            c.add(6, f"CTA text {cta_text} on {cta_bg} = {ratio:.2f}:1 (AA). Readable at a glance.")
        elif ratio >= 3:
            c.add(4, f"CTA text {cta_text} on {cta_bg} = {ratio:.2f}:1. Large-text pass only.")
            c.fix("Raise CTA text contrast to 4.5:1; the CTA should be the highest-contrast element on the card.")
        else:
            c.add(1, f"CTA text {cta_text} on {cta_bg} = {ratio:.2f}:1. The button label is hard to read.")
            c.fix("Fix CTA text/background contrast to 4.5:1 or better.")
    else:
        c.fix("Set colors.cta_bg and colors.cta_text so CTA contrast can be verified.")
    if cta_bg and bg:
        separation = contrast_ratio(cta_bg, bg)
        if separation >= 3:
            c.add(4, f"CTA block vs page background = {separation:.2f}:1. The button pops off the card.")
        elif separation >= 1.8:
            c.add(2, f"CTA block vs page background = {separation:.2f}:1. Visible, but not commanding.")
            c.fix("Give the CTA block stronger separation from the background; it must be findable in under a second.")
        else:
            c.add(0, f"CTA block vs page background = {separation:.2f}:1. The button blends into the card.")
            c.fix("Make the CTA the highest-contrast block on the creative: saturated fill or dark pill on light ground.")
    return c


def score_whitespace(spec):
    c = Criterion("Whitespace", 15)
    pct = spec.get("whitespace_pct")
    if pct is None:
        c.fix("Estimate whitespace_pct in the spec; unmeasured density is usually overfilled density.")
        return c
    try:
        pct = float(pct)
    except (TypeError, ValueError):
        raise ValueError(f"whitespace_pct must be a number, got {pct!r}") from None
    if 30 <= pct <= 40:
        c.add(15, f"{pct:.0f}% whitespace: inside the 30-40% band where hierarchy breathes.")
    elif 25 <= pct < 30 or 40 < pct <= 50:
        c.add(11, f"{pct:.0f}% whitespace: close to the 30-40% band.")
        c.fix("Nudge whitespace into 30-40%: trim an element or enlarge the focal point.")
    elif 20 <= pct < 25 or 50 < pct <= 60:
        c.add(6, f"{pct:.0f}% whitespace: {'cramped' if pct < 30 else 'sparse'}; hierarchy suffers.")
        c.fix("Rebalance toward 30-40% whitespace. " +
              ("Remove the weakest element first." if pct < 30 else "Enlarge the hook/focal point to own the space."))
    else:
        c.add(2, f"{pct:.0f}% whitespace: {'a wall of content' if pct < 30 else 'mostly empty; nothing anchors the eye'}.")
        c.fix("Rebuild the layout around 30-40% whitespace with one clear focal point.")
    return c


def score_focal(spec):
    c = Criterion("Single focal point", 10)
    n = spec.get("focal_points")
    if n is None:
        c.fix("Declare focal_points. If you cannot name the one thing seen first, there isn't one.")
        return c
    n = int(n)
    if n == 1:
        c.add(10, "1 focal point: the eye knows where to land.")
    elif n == 2:
        c.add(5, "2 focal points: they split the first glance.")
        c.fix("Demote one focal point (smaller, lower contrast) so hierarchy reads hook -> focal -> support -> CTA.")
    elif n == 3:
        c.add(2, "3 focal points: a committee, not a hierarchy.")
        c.fix("Keep one focal point; everything else becomes support.")
    else:
        c.add(0, f"{n} focal points: visual noise. System 1 gives up and scrolls.")
        c.fix("Cut to a single focal point. Hierarchy: hook -> focal -> support -> CTA.")
    return c


def score_trigger(spec):
    c = Criterion("Psychological trigger + goal fit", 10)
    trigger = (spec.get("trigger") or "").strip().lower()
    goal = (spec.get("goal") or "").strip().lower()
    if not trigger:
        c.fix("Name the trigger (curiosity, specificity, loss-aversion, identity...). Pretty is not a trigger.")
        return c
    if trigger in BANNED_TRIGGERS:
        c.add(0, f"Trigger '{trigger}' is banned: fake proof/scarcity/before-after destroys trust and can breach ad policy.")
        c.fix("Replace it with an honest trigger: specificity, real social proof, or curiosity that the product actually resolves.")
        return c
    if trigger not in TRIGGER_GOAL_FIT:
        c.add(4, f"Trigger '{trigger}' is present but not in the known set; fit cannot be verified.")
        c.fix("Use a named trigger from the skill's trigger library so goal fit is deliberate, not accidental.")
        return c
    if goal in TRIGGER_GOAL_FIT[trigger]:
        c.add(10, f"'{trigger}' fits the '{goal}' goal.")
    elif not goal:
        c.add(6, f"Trigger '{trigger}' is named, but no goal is declared to check fit against.")
        c.fix("Declare the goal (sale/click/lead/save/share/follow/awareness); design without a goal is decoration.")
    else:
        c.add(5, f"'{trigger}' is a real trigger but a weak match for a '{goal}' goal.")
        fits = ", ".join(sorted(t for t, goals in TRIGGER_GOAL_FIT.items() if goal in goals))
        c.fix(f"For '{goal}', stronger triggers: {fits}.")
    return c


def score_hierarchy(spec):
    c = Criterion("Support hierarchy (subhead)", 5)
    subhead = (spec.get("subhead") or "").strip()
    headline = (spec.get("headline") or "").strip()
    if not subhead:
        c.add(2, "No subhead: the hook must do all the explaining alone.")
        c.fix("Add one subhead line that resolves the hook's tension and names who it is for.")
        return c
    words = len(subhead.split())
    if words <= 20:
        c.add(5, f"Subhead is {words} words: supports the hook without competing.")
    elif words <= 30:
        c.add(3, f"Subhead is {words} words: borderline; it starts to compete with the hook.")
        c.fix("Trim the subhead to 20 words or fewer; detail belongs on the landing page or next slide.")
    else:
        c.add(1, f"Subhead is {words} words: a second headline in smaller type.")
        c.fix("Cut the subhead to one line, 20 words max.")
    if headline and subhead.lower() == headline.lower():
        c.points = min(c.points, 1)
        c.fix("Subhead repeats the headline. It must add information, not echo.")
    return c


def band_for(score):
    if score >= 85:
        return "Scroll-stopper"
    if score >= 70:
        return "Strong"
    if score >= 50:
        return "Leaky"
    if score >= 30:
        return "Weak"
    return "Invisible"


def validate_spec(spec):
    """Reject malformed values (bad hex, non-numeric fields) up front."""
    colors = spec.get("colors") or {}
    if not isinstance(colors, dict):
        raise ValueError("colors must be an object of hex values")
    for key, value in colors.items():
        if key.startswith("_comment"):
            continue
        parse_hex(value)  # raises ValueError with a clean message
    if spec.get("claims") is not None and not isinstance(spec["claims"], list):
        raise ValueError("claims must be a list of strings")
    if spec.get("focal_points") is not None:
        try:
            int(spec["focal_points"])
        except (TypeError, ValueError):
            raise ValueError(
                f"focal_points must be an integer, got {spec['focal_points']!r}") from None


def score_spec(spec):
    validate_spec(spec)
    criteria = [
        score_headline(spec),
        score_claims(spec),
        score_headline_contrast(spec),
        score_cta(spec),
        score_whitespace(spec),
        score_focal(spec),
        score_trigger(spec),
        score_hierarchy(spec),
    ]
    total = round(sum(c.points for c in criteria))
    return total, band_for(total), criteria


def main(argv=None):
    parser = argparse.ArgumentParser(description="Score a creative spec 0-100.")
    parser.add_argument("spec", help="path to creative-spec JSON")
    parser.add_argument("--json", action="store_true", help="emit JSON instead of text")
    parser.add_argument("--min-score", type=int, default=None,
                        help="exit 1 if the score is below this (for CI gates)")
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

    try:
        total, band, criteria = score_spec(spec)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps({
            "score": total,
            "band": band,
            "goal": spec.get("goal"),
            "platform": spec.get("platform"),
            "criteria": [c.as_dict() for c in criteria],
        }, indent=2))
    else:
        title = spec.get("headline") or "(no headline)"
        print(f"Creative: {title}")
        print(f"Goal: {spec.get('goal', '?')}   Platform: {spec.get('platform', '?')}")
        print(f"SCORE: {total}/100  [{band}]")
        print("-" * 64)
        for c in criteria:
            print(f"{c.name}: {c.points:.0f}/{c.max_points}")
            for reason in c.reasons:
                print(f"  - {reason}")
            for fix in c.fixes:
                print(f"  FIX: {fix}")
        fixes = [f for c in criteria for f in c.fixes]
        print("-" * 64)
        if fixes:
            print(f"Top fixes ({len(fixes)}):")
            for i, fix in enumerate(fixes[:3], 1):
                print(f"  {i}. {fix}")
        else:
            print("No fixes. Ship it, then A/B test one variable at a time.")

    if args.min_score is not None and total < args.min_score:
        print(f"error: score {total} is below --min-score {args.min_score}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
