## Platform Addendum: Native macOS (SwiftUI & AppKit)

Apply these checks alongside the core passes for native macOS desktop and menu bar apps.

### D1. Popover Pixel-Width & SwiftUI Layout Modifiers
- Compute exact available inner width (`popoverWidth - outerPadding*2 - cardPadding*2`) against worst-case numeric values, units, profile names, and error messages.
- Require `.lineLimit(1)` + `.fixedSize(horizontal: true, vertical: false)` on compact numeric readouts and steppers so values never break mid-number/unit.
- Require `.fixedSize(horizontal: false, vertical: true)` on error banners and multi-line alerts so full messages never truncate silently.

### D2. `NSPopover` Tooltip Caveat
- Native SwiftUI `.help(...)` carries a ~1.2 s delay and behaves unreliably inside transient `NSPopover` windows.
- For icon-only status bars, toolbar glyphs, and telemetry charts inside popovers, require a fast, responsive SwiftUI `.onHover` floating tooltip **in addition to** `.help(...)` for accessibility.

### D3. Native macOS & Liquid Glass Polish
- **True Liquid Glass**: Never stack an opaque or milky translucent fill (e.g. `Color.white.opacity(...)`) directly beneath `.glassEffect(.regular)` — it destroys live backdrop refraction.
- **Popover resizing**: Never paint an inner background rectangle that shrinks smaller than a `MenuBarExtra` window when switching tabs. Prefer `NSStatusItem` + `NSPopover` with `sizingOptions = .preferredContentSize` so the glass container resizes cleanly per tab.
- **Menu bar ergonomics**: Left-click toggles the popover; **right-click** on the status bar icon opens a native `NSMenu` (Status, Refresh, Sign Out, Quit) instead of cluttering the popover footer or login card with quit/sign-out buttons.
- **CLT-only build hygiene** *(when applicable)*: Verify no `@State` macro (`SwiftUIMacros`) or Xcode-only framework slips into SwiftPM targets intended to build with Command Line Tools alone.

### D4. Swift Contract & Concurrency Hygiene
- Flag any non-optional `Decodable` field that can arrive as `null` in live API payloads (prefer explicit optionals or resilient decoding tested against realistic JSON).
- Flag async test or view-model patterns that risk `@MainActor` deadlock (e.g. `Task` + `DispatchSemaphore.wait()` on the main thread).
