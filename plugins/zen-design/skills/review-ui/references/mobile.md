## Platform Addendum: Mobile (Mobile Web, iOS & Android)

Apply these checks alongside the core passes for mobile web viewports, responsive phone layouts, and native iOS/Android screens.

### M1. Touch Ergonomics & Thumb Reach
- Every interactive control (buttons, icon triggers, list actions, close icons, tab items) MUST meet minimum tap-target size (`>= 44×44 pt` on iOS/web or `>= 48×48 dp` on Android) with enough spacing between adjacent targets to prevent mis-taps.
- Place frequent primary actions within comfortable thumb reach (bottom bar, bottom sheet, or lower third); avoid burying primary controls behind tiny top-corner icons.
- Interactive elements MUST show immediate pressed/active state feedback on tap.

### M2. Zero Hover Dependency
- Reject any pattern that hides essential labels, actions, status meanings, or error details behind `:hover` tooltips.
- Replace hover-only discoverability with concise visible labels, unmistakable icons paired with context, or explicit tap/long-press/sheet disclosure.

### M3. Small-Screen, Safe Areas & Virtual Keyboard
- Audit narrow widths (`320 px` and `390 px`) for horizontal overflow, squished multi-column rows, cramped segmented controls, and mid-unit wrapping. Prefer single-column priority stacking over squeezed side-by-side grids.
- Verify safe-area inset handling (`env(safe-area-inset-*)` / native safe areas) so headers, sticky CTAs, and bottom bars never collide with the status bar, notch/Dynamic Island, or home indicator.
- Verify form inputs and primary submit actions stay visible and reachable when the on-screen keyboard opens (no fixed-height overlays trapping or covering the CTA).

### M4. Glanceable Typography & Mobile Ergonomics
- Enforce readable minimum body text (`>= 14–16 px` on mobile web; Dynamic Type / system font scaling without clipping or overlapping on native) and high contrast readable outdoors/under glare.
- Verify mobile navigation patterns feel natural and reversible: swipe/back dismissal preserves unsaved context or confirms cleanly, dismissed sheets/cards can be reopened in 1 tap, and loading/offline/empty states stay honest without layout jumps.
