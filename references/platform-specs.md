# Platform Specs

> **Verify note (Dec 2026):** sizes and safe zones below reflect platform behavior as of December 2026 research. Platforms change crops, UI overlays, and recommended sizes without notice. Re-verify against each platform's current help/ads specs before a large batch or paid campaign, and update this note's date when you do.

Export sRGB, JPG quality ≥ 90 or PNG for text-heavy graphics. Export at the sizes below (they already account for retina downscaling); do not export smaller and upscale.

## Instagram

| Format | Size | Ratio | Safe zone / notes |
|---|---|---|---|
| Feed post | 1080×1350 | 4:5 | Max feed height; margins ≥ 64px |
| Carousel | 1080×1350 | 4:5 | All slides same size; swipe cue bottom-right |
| Square (legacy) | 1080×1080 | 1:1 | Only when 4:5 is cropped by context |
| Story | 1080×1920 | 9:16 | Keep content out of top ~250px (profile UI) and bottom ~250px (reply box) |
| Reel cover | 1080×1920 | 9:16 | Hook/focal inside center 1080×1350; profile grid crops to ~3:4 center |

## Facebook

| Format | Size | Ratio | Safe zone / notes |
|---|---|---|---|
| Feed image | 1080×1350 | 4:5 | Portrait takes more feed space than landscape |
| Link share | 1200×630 | 1.91:1 | Keep hook inside center 1080×630; edges may crop |
| Story / Reel cover | 1080×1920 | 9:16 | Same UI caution as Instagram; bottom ~350px covered in-feed |

## TikTok

| Format | Size | Ratio | Safe zone / notes |
|---|---|---|---|
| Video / cover | 1080×1920 | 9:16 | Right ~120px column = action buttons; bottom ~350px = caption/UI; top ~150px = search/tabs. Keep hook center-left, above bottom UI |

## YouTube

| Format | Size | Ratio | Safe zone / notes |
|---|---|---|---|
| Thumbnail | 1280×720 | 16:9 | Bottom-right ~18%×12% covered by duration badge; test at 210px wide; ≤ 4 words |
| Shorts cover/frame | 1080×1920 | 9:16 | Bottom ~400px and right column covered by UI |
| Community post | 1080×1080 or 1080×1350 | 1:1 / 4:5 | Feed behavior similar to Instagram |

## Pinterest

| Format | Size | Ratio | Safe zone / notes |
|---|---|---|---|
| Standard pin | 1000×1500 | 2:3 | Taller than 2:3 crops in feed; text ≤ 20% area; readable at ~236px wide |
| Idea Pin / carousel frame | 1080×1920 | 9:16 | Each frame standalone-readable |
| Video pin | 1080×1920 | 9:16 | Hook in first frame + in-image title |

## LinkedIn

| Format | Size | Ratio | Safe zone / notes |
|---|---|---|---|
| Feed image | 1200×627 or 1080×1350 | 1.91:1 / 4:5 | Portrait 4:5 takes more feed space; document/carousel posts render as swipeable PDF |
| Carousel (document) | 1080×1350 | 4:5 | Export slides as PDF pages in order |

## X (Twitter)

| Format | Size | Ratio | Safe zone / notes |
|---|---|---|---|
| Feed image | 1600×900 | 16:9 | Timeline crops taller images; keep hook in center band |
| Portrait (cropped preview) | 1080×1350 | 4:5 | Preview crops top/bottom — hook must survive center crop |

## Universal rules

- Margins ≥ 6% of canvas width; nothing important within 48px of any edge at 1080 wide.
- Design at full size, judge at feed size: phone-width preview for feed, 210px for YouTube, 236px for Pinterest.
- Text-heavy graphics: PNG to avoid JPG artifacts on type edges. Photos: JPG ≥ 90 quality.
- File naming: `platform_goal_archetype_vN.ext` (e.g. `ig_sale_price-contrast_v2.png`) so variants stay traceable.
