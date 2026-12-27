## Format Addendum: Vertical `9:16` Mobile Shorts

Apply these checks alongside the core passes whenever reviewing `9:16` vertical videos targeting mobile feeds (YouTube Shorts, Instagram Reels, TikTok, or mobile X).

### V1. Universal `19.5:9` & `20:9` Phone Safe Zones
Inspect **both** `safe_zone_sheet.png` **and** `phone_preview.png` (`390×844` iPhone `19.5:9` + `390×867` Android `20:9`) produced by `inspect_video.py`:
- **Upper safe box:** `x: 12.6%..87.4%` (`136..944` on `1080×1920`), `y: 11.5%..45.8%` (`220..880`).
- **Lower safe box (clearing right action rail):** `x: 12.6%..74.5%` (`136..805` on `1080×1920`), `y: 45.8%..78.1%` (`880..1500`).
- Flag any headline, key label, badge, subtitle, or focal graphic that collides with the side bezel crop (`x < 10%` / `x > 90%`), top status bar / Dynamic Island / punch-hole (`y < 11.5%`), bottom caption/nav HUD (`y > 79%`), or inward right-rail action stack (`x > 74.5%` below `y = 45.8%`) as `Blocker` or `Major`.

### V2. Full-Frame Edge & Composition Audit (Mandatory)
Never inspect only the center safe box and miss outer-edge eyesores:
- **Top band (`y: 0..20%`):** Flag unwanted simulation/particle bleed behind the headline, Dynamic Island, or top HUD.
- **Bottom band (`y: 80..100%`):** Flag dead flat-black letterbox-like voids (`> 12–15%` empty black margin — aim for a full-bleed `~95%` fullscreen feeling).
- Flag either defect as `Major` (`FIX_BEFORE_POSTING`), never a clean `SHIP`.

### V3. Mobile Hook & Retention Dynamics
- **Frame-0 visual life:** Check that `t = 0.00 s` opens with immediate visual clarity and motion rather than a blank fade-in or frozen static frame (`0` unintended `frozen_segments`).
- **Audio hook & hot-end (when scored/voiced):** Verify `open_1s_rms_db >= -22 dB` (warn `< -24 dB`) so scrolling viewers hear immediate energy, and `tail_1s_rms_db >= -25 dB` (warn `< -30 dB`) unless an intentional fade/outro was requested.
