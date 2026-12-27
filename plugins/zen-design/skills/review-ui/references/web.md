## Platform Addendum: Web & Desktop Browser

Apply these checks alongside the core passes for every web app, browser dashboard, or HTML/CSS/SVG mockup.

### W1. Viewport, Toolbar Budget & CSS Layout Math
- Audit target desktop widths (`1280–1440 px` at 2× Retina) and any supported narrow/split-screen widths (including when a side drawer or modal is open) for unintended horizontal scroll, clipped badges/buttons, or stretched grid rows leaving `> 40%` dead whitespace.
- **Floating overlay & toolbar crowding**: Flag video, map, or canvas top/bottom overlays carrying `> 4–5` interactive pills/selects or overflowing their container width; require moving setup, import, and source-switching controls into a unified settings drawer or parent header.
- **Cross-screen consistency**: Verify shared workflows (source selection, file import, batch actions, filters, export, cancel/undo) use consistent labels, homes, and visual hierarchy across every route rather than duplicating slightly different triggers on multiple screens.
- Require `font-variant-numeric: tabular-nums` and `whitespace-nowrap` on compact live counters, prices, timestamps, and unit readouts so digits never jitter or break across lines.
- Verify long user strings and inline error banners wrap cleanly without breaking card geometry or hiding sibling controls.

### W2. Hover, Keyboard Focus & Discoverability
- Interactive elements MUST provide both `:hover` feedback and a visible `:focus-visible` ring (never remove outlines without an explicit accessible replacement).
- Enforce cursor honesty: `cursor-pointer` only on truly interactive elements, never on static cards or read-only badges.
- Every icon-only button, truncated title, and status glyph MUST have an accessible name (`aria-label` / visible label) and a responsive tooltip.

### W3. Browser Runtime & Visual Hygiene
- Inspect rendered screenshots and live walkthrough output for broken images, opaque rectangular backgrounds on overlaid sprites (require native alpha PNG or crisp vector SVG), font fallbacks, and console/network errors.
- Check WCAG AA text contrast across every active theme polarity (light/dark) — never hide required labels in pale gray or tiny sub-11 px text.
- Verify animations respect `prefers-reduced-motion`, advance cleanly without layout thrash, and deep links / filter links actually apply their implied state on load.
