# Typography

Type is usually the hook. Treat it as the hero image, not as a caption on the hero image.

## Mobile-first sizing (1080px-wide canvas)

Feeds render your 1080px canvas at ~360–430px wide on phones — roughly 1/3 scale. Design at 1080, judge at 360.

| Role | Size at 1080 wide | At phone (÷3) | Rule |
|---|---|---|---|
| Hook / display | 90–160px | 30–53px | 2–3× body; ≤ 6 words, ≤ 3 lines |
| Sub-hook / support | 40–56px | 13–19px | One sentence max |
| Body / list | 34–44px | 11–15px | Never below 32px at 1080 wide |
| Caption / handle | 26–32px | 9–11px | Corner only; legibility optional, presence is the point |

YouTube thumbnails (1280×720) render as small as ~210px wide: hook 100–150px, ≤ 4 words. Pinterest pins render ~236px wide from 1000px: hook ≥ 72px. See `platform-specs.md`.

## Scale and hierarchy

- Max **2 typefaces, 3 sizes** per creative. Display / body / caption ≈ **4 : 1.6 : 1**.
- Weight does hierarchy work before size does: ExtraBold hook vs Regular support reads instantly.
- One accent word per hook (color or weight change), never per line. If three words are highlighted, none are.
- Line-height: display 0.95–1.1, body 1.25–1.4. Letter-spacing: display −1% to −2% (tight = premium), all-caps labels +4% to +8%.
- Alignment: left-aligned for editorial/utility, centered only for quote/identity and announcement archetypes. Ragged center-aligned lists read amateur.

## Pairing patterns

| Pattern | Pairing | Signals |
|---|---|---|
| Editorial authority | Heavy grotesque (Poppins ExtraBold, Inter Tight) + Inter/Plus Jakarta Sans body | Modern expert, premium |
| Typography sandwich | Heavy sans + script accent word | Pinterest pattern interrupt, feminine/lifestyle |
| Serif contrast | Editorial serif display (Playfair, Fraunces) + clean sans body | Luxury, beauty, editorial |
| Mono utility | Grotesque display + mono labels/numbers (JetBrains Mono, Space Mono) | Tech, data, framework/checklist |
| Handwritten native | Marker/hand font on plain field | UGC-native, different-from-feed |

Script and hand fonts: accent words only, never body, never more than ~3 words — legibility collapses at feed size.

## Bangla + Latin pairing

- Pair **Hind Siliguri** (clean, modern, good at display weights) or **Noto Sans Bengali** (widest glyph coverage) with Inter/Poppins for Latin. Match x-height visually, not by nominal px — Bangla glyphs sit differently; set Bangla display 4–8% larger than Latin at the same hierarchy level and check side by side.
- Test conjuncts and vowel signs at final display size before shipping; broken shaping (tofu, detached matra) kills credibility instantly. Render through a real text engine (browser/PIL with libraqm) — never image-gen Bangla text.
- Formal address in Bangla creative where the brand requires it (আপনি/আপনার vs তুমি/তোমার) is a brand decision — confirm with the user, do not default silently.
- Mixed-script hooks: one script carries the hook, the other supports. Alternating scripts word-by-word destroys the 2-second read.

## Type failure modes

- Hook wraps to 4+ lines → cut words, not font size. A smaller hook is a weaker stop.
- Thin weights (Light/Regular) at display size on photos → disappears. Display = Bold minimum.
- Justified text, hyphenation, widows in a 3-line hook → re-break lines manually; line breaks are meaning.
- Drop shadows/outlines as a crutch for contrast → fix the background (scrim/band) instead. One subtle shadow for lift is craft; a heavy outline is a confession.
- ALL CAPS for a full sentence → shouting and slower to read. Caps for ≤ 4-word hooks and labels only.
