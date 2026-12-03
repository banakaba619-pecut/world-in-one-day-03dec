# Asset manifest — news-image v3 (The World in One Day, 3 Dec 2026)

All paths relative to `design/`. Entry PNG: 1024×1024, 648,617 bytes,
sha256 `7499bda04c64776e5deac2269c3b2908ce33e00be83ad8e9a0333b77b39320c4`.

## Scenes (13; JPG q82 unless noted)

Reused from v2 (`~/workspace/news-image-20261203-v2/design/scenes/`), copied
then re-encoded at JPEG q82, same pixel widths as v2. No scene was
regenerated except the Kim train.

- scenes/hero-kyiv.jpg — 15,296 B, 480×160 (hero 1, Kyiv)
- scenes/hero-sumatra.jpg — 28,302 B, 480×320 (hero 3, Sumatra)
- scenes/hero-kim-train-v3.jpg — 47,823 B, 480×320 (small card 12, Kim visit)
  NEW in v3: generated from Lane C's verbatim prompt (dark-green high-speed
  train leaving a Beijing station, train ≥50% of frame, no palace gate, no
  text). Raw generation: scenes/raw/media-generation-hero-kim-train-v3-*.webp
  (1920×1280). Acceptance checked by eye: train dominates, handshake figures
  small on the platform, red flags, navy skyline, no gate, no text.
- scenes/small-odesa-ship.jpg — 7,266 B, 320×107 (card 4)
- scenes/small-riyadh.jpg — 18,391 B, 320×213 (card 6)
- scenes/small-hormuz-tanker.jpg — 10,739 B, 320×107 (card 7)
- scenes/small-gaza-tents.jpg — 11,032 B, 320×213 (card 8)
- scenes/small-sudan.jpg — 8,433 B, 320×107 (card 10)
- scenes/small-myanmar-school.jpg — 14,187 B, 320×213 (card 9)
- scenes/small-papua.jpg — 8,796 B, 320×107 (card 22)
- scenes/small-huang-hearing.jpg — 8,890 B, 320×107 (card 27)
- scenes/small-clipper.jpg — 7,193 B, 320×107 (card 28)
- scenes/small-elnino.jpg — 7,617 B, 320×107 — COPIED but NOT displayed:
  El Niño is an ALSO text row in v3 (story 26); its scene slot went to the
  2°C chart. Kept in the folder so the reuse set stays complete.

Total scenes bytes (displayed 13): ~195,000.

## Code-drawn SVG

- svg/temp-chart-2c.svg — 1,246 B, viewBox 0 0 328 84. November 2026 monthly
  temperature-anomaly bars (Jan–Nov, navy; Nov red at 2.05°C), dashed gold
  2.0°C line with a 10 px label, "NOV" label. Drawn at the exact display
  aspect (328×84 hero image area) so nothing is cropped — an earlier 322×96
  version clipped the "2.0°C" and "NOV" labels and was redrawn.
- svg/world-map-v3.svg — 6,800 B, viewBox 0 0 720 340. Redrawn world map:
  full continents (North America incl. Greenland, South America, Africa,
  Eurasia + Europe, Australia + New Zealand, UK, Japan, Indonesia), sea
  #BFD9DE, land #7A9B6D, graticule white. 13 pins (Lane B numbering):
  1 Kyiv, 2 Nov +2.05°C (mid-Pacific, global), 3 Sumatra, 4 Odesa,
  6 Riyadh, 7 Hormuz, 8 Gaza, 9 Myanmar, 10 Blue Nile, 12 Beijing,
  22 Jayapura, 27 Washington, 28 Clipper (Cape Canaveral).

## Composition

- composition.html — the page source (offline: Georgia/Arial system fonts
  only, no CDN, no webfont). Grid 1024×1024: masthead 40, dateline 60,
  IN NUMBERS 56, heroes 191, small grid 334, ALSO 159, timeline 18,
  bottom 119, footer 26 (measured; sums to 1024 with inter-zone margins).
- Render: `node ~/workspace/shot-tool/shot-news-v3.mjs` (puppeteer-core,
  sandboxed Chromium, file:// URL) writes `../entry.png` + `../render-report.json`.
  Last render: 0 broken images, 0 console errors, 0 page overflow,
  0 card internal overflow, 0/19 ALSO rows truncated.

## Notes

- Small-card summaries were trimmed to ≤74 characters (2 lines at 10 px)
  so no card overflows its 160 px row. Content cut by trimming (not by
  dropping stories): the Lahij drone detail left the Riyadh card, "143
  killed" left the Myanmar card, "12 hours of closed testimony" left the
  Huang card — all three facts remain in NEWS-SOURCES.md.
- File size 648,617 B is above the 300–400 KB estimate: measured JPEG
  quality moves the final PNG by <2% (q68 vs q82 per-scene display PNG),
  so the size comes from the larger scene areas (220k photographic px,
  +45% vs v2) and the illustrations' own texture. The sanctioned step-down
  (q78, hero width 440) would save ~2–5% and was not applied; no content
  was cut and no palette crush was used. The size sits inside the leaders'
  observed range (186–783 KB) and under the 1 MiB limit.
