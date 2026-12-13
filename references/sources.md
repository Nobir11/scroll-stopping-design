# Sources and Evidence Notes

Research compiled December 2026. All URLs accessed **2026-12-13**.

## Labeling policy

- **Reported pattern / heuristic:** practitioner-reported findings (agency blogs, creator teardowns, platform-trend summaries). Useful for design decisions; not controlled experiments. This skill labels them as heuristics wherever they appear (e.g. hook window ~1.4–2.3s, trends lasting ~2× longer on Pinterest, creative fatigue in ~3–7 days).
- **Established principle:** widely replicated psychology/design findings (System 1/2 processing, loss aversion, mere exposure, cognitive-load limits, WCAG contrast floors). Applied here to feed creative.
- **No invented statistics:** this skill does not present made-up percentages, lift figures, or benchmark CTRs as fact. Any number in an example is either a design parameter (px, ratio, hex), a clearly labeled heuristic, or placeholder copy the user must replace with their real proof.

## Sources

### Pinterest
- Adobe Express — Pinterest trends: https://www.adobe.com/express/learn/blog/pinterest-trends
  (2026 "grounded optimism", personal exploration over status, trend longevity)
- Behance — Pinterest 2026 Visual Strategy / Editorial Design Kit: https://www.behance.net/gallery/242173267/Pinterest-2026-Visual-Strategy-Editorial-Design-Kit
  (typography sandwich, 70/30 whitespace, frame-break, 3D layering, palette families)
- AdFirm — Pinterest Ads 2026: https://www.adfirm.net/blog/pinterest-ads-2026/
  (visual search intent, purchase intent, format guidance)
- AI Advantage Agency — Pinterest ad creative for ecommerce: https://aiadvantageagency.com/pinterest-ad-creative-for-ecommerce/
  (lifestyle over product-on-white, in-image text, save behavior)
- Spilno Agency — Pinterest Ads guide: https://spilnoagency.com.ua/en/instructions-us/pinterest-ads-guide
  (2:3 standard, text ≤20%, logo placement, native phrasing, static vs video)

### Psychology of ad creative
- GetKoro — Psychology of ad creatives: colors, emotions, layouts: https://getkoro.app/blog/psychology-of-ad-creatives-colors-emotions-layouts
  (color/emotion mapping, layout hierarchy)
- WebTools — Creative strategy guide: https://webtools.co/articles/creative-strategy-guide
  (creative testing structure, metrics framing)
- Modern Marketing Institute — 7 psychology principles behind scroll-stopping paid ads: https://www.modernmarketinginstitute.com/blog/7-psychology-principles-behind-scroll-stopping-paid-ads-and-how-to-apply-each-one-to-your-creative
  (pattern interrupt, curiosity gap, loss aversion, social proof)
- Modern Creator / AdsWithSimon — Psychology of high-converting static ads (2026-10-18): https://moderncreator.app/2026-10-18-adswithsimon-the-psychology-of-high-converting-static-ads
  (static ad structure, plain/UGC vs polished, hook mechanics)

## How claims map to references

| Claim used in this skill | Where | Evidence type |
|---|---|---|
| Hook window ~1.4–2.3s | SKILL.md, psychology-triggers.md | Heuristic; sources vary |
| Cognitive load = #1 killer; one message, max 3 claims | SKILL.md, psychology-triggers.md | Established principle + practitioner consensus |
| Pattern interrupt is relative to feed grammar | psychology-triggers.md, color-system.md | Established principle, practitioner-applied |
| Loss aversion > gain framing in direct response | psychology-triggers.md, ad-creative.md | Established principle; magnitude varies |
| Mere exposure constants; fatigue ~3–7 days heavy delivery | psychology-triggers.md, ad-creative.md | Principle established; fatigue window heuristic |
| Plain/UGC often beats polished in ad feeds | psychology-triggers.md, ad-creative.md | Reported pattern |
| Pinterest = visual search, high purchase intent, trends ~2× longer | pinterest-patterns.md | Reported pattern |
| 2026 "grounded optimism" | pinterest-patterns.md | Platform-trend reporting |
| Pin 2:3 / 1000×1500, text ≤20%, logo corner, in-image titles | pinterest-patterns.md, platform-specs.md | Platform guidance via sources above; verify per platform-specs note |
| Static pins often outperform video on Pinterest | pinterest-patterns.md | Reported pattern |
| Contrast floors 4.5:1 body / 3:1 large | color-system.md, critique-rubric.md | WCAG accessibility standard |
| Platform sizes/safe zones | platform-specs.md | Dec 2026 snapshot; re-verify before large batches |

## Maintenance

When a source is superseded or a platform spec changes, update the reference and this file in the same change, with the new access date. Do not silently upgrade a heuristic to a fact.
