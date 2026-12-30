---
name: publish-an-epub
description: Use when invoked via /publish-an-epub, when turning a playbook, report, domain guide, technical monograph, or long Markdown document into an illustrated Apple Books-ready EPUB 3 for iPad or e-reader reading, or when generating a cohesive Ligne Claire editorial cover, matching Nano Banana illustrations, and validated EPUB 3 package.
---

# Publish an EPUB (`/publish-an-epub`)

Turn any structured Markdown guide, playbook, research report, or technical handbook into a **publication-grade, illustrated EPUB 3** tuned for **Apple Books on iPad**, locked to the **Ligne Claire Éditoriale** visual system (*Stripe Press* × Franco-Belgian clean ink).

## When to skip

Skip for short answers, code-only docs, or quick scratch notes better left as plain Markdown.

## Locked visual identity (Ligne Claire Éditoriale)

Read [references/ligne-claire-editorial.md](references/ligne-claire-editorial.md) for the exact cover prompt contract, interior plate prompt recipe, Apple Books CSS design tokens, and anti-glitch checklist.

- **Cover (`3:4` portrait)**: `#FAFAFA` gallery paper framed by a sharp `1.5 px` `#18181B` charcoal border, royal-blue top category pill (`#1D4ED8`), bold Swiss display title, subtle tracked subtitle, crisp rule separator, and a flat Ligne Claire human-action centerpiece overlaid with minimalist geometric data/trajectory accents.
- **Interior plates (`16:9` landscape)**: uniform fine charcoal ink outlines (`#18181B`) on `#FAFAFA` gallery white with restrained flat spot colors (`#1D4ED8` royal blue, `#1D1D1F` charcoal, `#DC2626` vermilion accent, `#059669` emerald highlight), zero gradients, zero 3D render gloss, zero stray symbols or duplicate objects.
- **Typography & CSS**: editorial serif headings (`"New York", Georgia, serif`) paired with ultra-readable system sans body (`-apple-system, "SF Pro Text", sans-serif`), `1 px` hairline borders, subtle `#FAFAFA` paper callouts, clean dark-mode fallback (`@media (prefers-color-scheme: dark)`), and `page-break-inside: avoid` on figures, tables, and cards.

## Workflow

### 1. Plan chapters & visual plates (4–6 plates max)

Before generating any images:

- Break the source Markdown into **5–8 crisp chapters** sized for comfortable iPad reading (each chapter focused on one mental model, workflow, or decision set).
- Select **1 flagship cover + 4–5 high-leverage interior illustrations** following **`show-dont-tell`** (`../show-dont-tell/references/rubric.md`, `Editorial, Playbook & Pitch` + `Diagram & Spatial Canvas`) where each diagram genuinely replaces 3 paragraphs of prose (ecosystems, spatial maps, before/after mechanics, 3-frame operational storyboards). Never generate decorative filler art.
- Decide exact figure placement and concise 1–2 line captions that reinforce the visual takeaway.

### 2. Generate illustrations sequentially with visual inspection

To avoid image-generation capacity bursts (`HTTP 503`), generate Nano Banana illustrations **one at a time** (sequentially via the `image-generator` subagent, using the exact Ligne Claire prompt recipe in [references/ligne-claire-editorial.md](references/ligne-claire-editorial.md)):

- Always match the exact target language of the book (e.g. exact accented French or crisp English) in every label specified in the prompt.
- Explicitly forbid clutter that breaks diagrams (e.g. *"only one ball/object at the focal point, zero stray floor numbers, zero gradients, zero 3D shading"*).
- **Inspect every generated image visually** (`read_file`) before moving to the next plate. Regenerate any plate with spelling errors, garbled labels, or broken spatial logic.

### 3. Build & validate the EPUB 3 package

Use the bundled stdlib builder script [scripts/build_epub.py](scripts/build_epub.py) (requires only Python 3 + macOS `sips` or Pillow for JPEG optimization) by passing a JSON book manifest (`book.json`) containing metadata, chapter XHTML files, and verified image paths:

```bash
python3 <skill-dir>/scripts/build_epub.py book.json --out <output-path>.epub
```

The builder enforces every Apple Books EPUB 3 invariant automatically:
1. `mimetype` (`application/epub+zip`) written **first** and **uncompressed (`ZIP_STORED`)**.
2. `META-INF/container.xml` + `META-INF/com.apple.ibooks.display-options.xml`.
3. Valid EPUB 3 `OEBPS/content.opf` (`properties="cover-image"` + legacy `<meta name="cover">` for thumbnail parity), `OEBPS/nav.xhtml` (`properties="nav"`), and `OEBPS/toc.ncx`.
4. Embedded `OEBPS/styles.css` (Ligne Claire Éditoriale Apple Books stylesheet) and Retina-optimized JPEG images (`1200 px` cover, `1600 px` interior plates).
5. **Post-build XML & asset verification**: parses every `.xml`, `.opf`, `.ncx`, and `.xhtml` file inside the zip with `xml.etree.ElementTree`, confirms every `<img>` `src` resolves inside `OEBPS/`, and verifies non-empty optimized images.

### 4. Deliver ready for iPad / AirDrop

Write the `.epub` to the user's requested destination (e.g. Desktop or project docs folder — keep scratch build files in the artifact scratch directory, never polluting the repo) and report the file link, file size, chapter count, and verified illustration list.
