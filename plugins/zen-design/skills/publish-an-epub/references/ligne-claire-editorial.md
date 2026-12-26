# Ligne Claire Éditoriale — Visual & CSS Specification

Locked house style for `publish-an-epub` (Apple Books on iPad). Combines **Stripe Press** typographic discipline with **Franco-Belgian Ligne Claire** editorial illustration (*L'Équipe Magazine* / *The New Yorker* instructional art).

---

## 1. Palette & visual tokens

| Token | Hex | Role |
| --- | --- | --- |
| Gallery paper | `#FAFAFA` | Illustration backgrounds, callout surfaces, figure mats |
| Pure white | `#FFFFFF` | Page canvas, clean interior cards |
| Ink charcoal | `#18181B` | Uniform fine pen outlines, primary typography, hairline rules |
| Deep anchor | `#1D1D1F` | Dark callout anchor cards, table headers, primary actor silhouettes |
| Editorial slate | `#52525B` | Subtitles, captions, secondary metadata |
| Hairline border | `#E4E4E7` | Subtle dividers, figure borders, table cell borders |
| Royal blue | `#1D4ED8` | Primary accent, category pills, trajectories, secondary actors |
| Vermilion red | `#DC2626` | Alert/priority highlights, critical boundaries, risk callouts |
| Emerald green | `#059669` | Specialist/distinct role highlights, compliance/verified badges |

---

## 2. Cover prompt contract (`3:4` portrait)

Always include these exact structural constraints when prompting `image-generator`:

- **Aspect ratio**: `portrait 3:4`.
- **Canvas & frame**: crisp `#FAFAFA` gallery paper with generous editorial margins and a sharp thin `#18181B` rectangular border frame.
- **Header strip (inside frame)**: small `#1D4ED8` pill badge top-left with short uppercase category text; short edition/date tag top-right in `#52525B`.
- **Title block**: huge bold Swiss grotesk main title in `#1D1D1F`, medium tracked uppercase subtitle in `#52525B`, separated from the art by a clean `1.5 px` horizontal charcoal rule.
- **Centerpiece (lower ~60%)**: flat **Ligne Claire** illustration of real human practitioners/action in the target domain, overlaid with crisp thin geometric lines, a subtle royal-blue trajectory or flow arc, one small vermilion-red highlight pill, and subtle emerald accent ticks.
- **Hard bans**: strictly light mode, zero gradients, zero 3D gloss, zero photographic clutter, zero typos in target language.

---

## 3. Interior plate prompt contract (`16:9` landscape)

Use one of three proven Ligne Claire plate archetypes:

1. **Isometric ecosystem / cutaway**: elevated 3/4 view connecting 2–4 real physical workspaces with orthogonal royal-blue flow arrows and compliance/constraint badges.
2. **2-panel side-by-side cause & effect**: two crisp `#FFFFFF` framed panels on `#FAFAFA` paper separated by a clean gutter, each with a numbered header (`1. ...`, `2. ...`) and a bottom takeaway pill.
3. **3-frame operational storyboard**: left-to-right 3-panel comic/editorial strip showing a time-pressured handoff (`1 · Trigger (0 s)` → `2 · Human check (25 s)` → `3 · Action (3 s)`).

**Mandatory anti-glitch guardrails in every interior prompt:**
- *"Uniform fine charcoal ink outlines (`#18181B`) on crisp `#FAFAFA` gallery paper with flat spot colors (`#1D4ED8`, `#1D1D1F`, `#DC2626`, `#059669`), zero gradients, zero 3D render look."*
- *"Only ONE focal object/ball/device per action scene; zero duplicate props; zero stray floating numbers or decorative gibberish text."*
- Quote every required label verbatim in the target language.

---

## 4. Apple Books EPUB 3 CSS architecture

The bundled stylesheet (`scripts/build_epub.py`) enforces:

- **Editorial typographic pairing**:
  - `h1`, `h2`: `"New York", "Iowan Old Style", Georgia, serif` — authoritative book feel that pairs naturally with Ligne Claire ink linework.
  - `body`, `table`, `.kicker`, `figcaption`: `-apple-system, "SF Pro Text", "Helvetica Neue", sans-serif` — effortless long-form scanning on Retina iPads.
  - `code`: `"SF Mono", Menlo, monospace`.
- **Crisp hairline framing**: `1 px solid #18181B` editorial rules under chapter titles, subtle `#FAFAFA` paper callouts with `3 px` left accent rules (charcoal, royal blue, or vermilion red), and `#1D1D1F` solid dark anchor callouts for key posture/closing takeaways.
- **Pagination hygiene**: `page-break-after: avoid` on headings; `page-break-inside: avoid` on `figure`, `table`, `.callout`, and `.qa-card` so captions never orphan across iPad page turns.
- **Graceful dark mode**: `@media (prefers-color-scheme: dark)` preserves legibility if the reader switches Apple Books to Night theme, while keeping light-mode Ligne Claire figures cleanly framed on soft white mats (`padding: 0.55em; background: #FAFAFA`) so ink lines never vanish against black pages.
