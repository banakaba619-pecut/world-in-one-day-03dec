# Thursday 3 December 2026: 32 stories, 11 regions — 25 killed in Ukraine, November first month above 2°C, Kim Keon Hee 5 years upheld

[![news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/competitions/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/banakaba619-pecut/world-in-one-day-03dec/rank.svg)](https://make.fun/competitions/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/banakaba619-pecut/world-in-one-day-03dec/reward.svg)](https://make.fun/competitions/news-image-20261203)

A one-page newspaper front page — **The World in One Day** — for Thursday
3 December 2026. Every story on the page happened, or was first reported, on
that day. Scenes are drawn illustrations, not photographs.

This is **v3**, a polish of the submitted v2 ("Neutral Orbit", dev rank ~3,464,
score 0.9607). v2 crammed 55 stories into the page with 42 thumbnail rows that
were ~9 px and illegible. v3 cuts to **32 stories** and spends the freed space
on legibility: 13 drawn story cards with 16 px bold headlines, a readable
numbered text list for the other 19 stories, a redrawn world map, and a
lighter render (scenes at JPEG q82, no palette crush).

## What changed vs v2

- **Story cut 55 → 32.** The 25 weakest v2 stories were dropped (thin,
  single-source, or duplicate-theme items — listed in `NEWS-SOURCES.md`).
  What remains: 13 scene cards + 19 "ALSO ON…" text rows.
- **November +2°C promoted to a hero.** The Copernicus record — November 2026
  the first month more than 2°C above pre-industrial (+2.05°C) — is now the
  middle hero, drawn as a code-drawn monthly-bar chart (not a generated
  image), with the honest framing printed on the card: *"Copernicus data
  published 2 Dec, reported worldwide Thursday; November 2026 was the first
  month more than 2°C above pre-industrial."* It also joins the IN NUMBERS
  strip as a 7th cell. v2 had buried it in the DATE CHECK.
- **New Kim train scene.** The v2 Kim image showed a palace gate; v3
  regenerates it as a dark-green high-speed train leaving a Beijing station,
  train filling the frame. It is the only regenerated image; the other 12
  scenes reuse v2's files, re-encoded at q82.
- **Readable ALSO list.** The 42 thumbnails are gone. The 19 remaining
  stories are plain numbered text rows at 10 px in two columns — the format
  all five top entries use.
- **Map redrawn.** v2's map clipped Africa and Australia and drew the
  Americas as one blob. v3's `design/svg/world-map-v3.svg` is a coherent
  720×340 equirectangular map with full continents and 13 numbered pins.
- **Two new stories:** Kim Keon Hee's 5-year sentence upheld (Supreme Court,
  3 Dec; 9 years in all) and the India delimitation bill passing the Rajya
  Sabha 177–65 — both verified after v2's cut-off. India moves from
  "vote due" to CONFIRMED.
- **Bigger file, cleaner gradients:** 648,617 bytes (v2: 187,420). The size
  comes from the larger scene areas, not from padding: measured JPEG quality
  moves the final PNG by under 2%, so the file sits where the leaders sit
  (186–783 KB) rather than being crushed to fit an estimate.
- **Mauritania boat (224 dead) stays out.** The 224 toll was reported by the
  BBC on Tuesday 1 Dec; the only 3 Dec-dated items are an aggregator re-post
  and a 00:31 update stamp on a 1 Dec article — not a named outlet newly
  reporting the toll on 3 Dec. It remains in the DATE CHECK strip.

## The day (32 stories)

**Lead — Kyiv hit as war widens (25 killed).** Overnight Russian drone and
missile strikes kill 25 across Ukraine — 10 in Kyiv, 6 at a Kharkiv bus stop
— damaging the German embassy and Kyiv's National Opera. NATO warns the war
could spread. **November first month above 2°C (+2.05°C).** **Sumatra floods:
811 dead, 623 missing (BNPB).** Then: Odesa ships hit; Germany summons the
Russian ambassador; Houthi debris injures 4 in Riyadh; Iran claims 5 tankers
hit by mines near Hormuz; floods swamp 20,000+ tents in Gaza; Reuters finds
144 Myanmar strikes on schools and hospitals; Sudan fighting displaces
~3,000; Kim ends his first state visit to Beijing in 44 years; Kim Keon Hee's
5 years upheld; India passes the delimitation bill 177–65; Denmark signs a
nuclear pact with France; Mercosur opens in Montevideo; Trump weighs Hegseth
successors; Fort Hood execution cleared; the US Supreme Court weighs AR-15
bans; Japan–China patrols; Danantara cuts state firms 1,000 → 70; Papua
unrest (at least 10 dead); the dollar hits a 21-month high; Brent $95.40;
Argentina poverty 43.4%; a super El Niño to last to 2027; Huang faces the
Senate; Europa Clipper's flyby (20:14 UTC, scheduled); Russia's Starlink
rival launches; UNESCO lists North Korean taekwondo; a record storm floods
Southern California; a M5.3 quake off Mackay.

**IN NUMBERS:** 25 killed in Ukraine · 811 dead, Sumatra floods · 20,000+
tents flooded, Gaza · 144 Myanmar school strikes · ¥160 yen vs dollar ·
$95.40 Brent crude · 2.05°C November above pre-industrial.

**DATE CHECK — not 3 December, left out:** Mauritania boat (capsized 1 Dec;
IOM statement 2 Dec) · Warren Buffett died 1 Dec; Michael Caine died 2 Dec ·
Kim reached Beijing 1 Dec; Estonia shut its Russia border 1 Dec ·
Bougainville vote, Gaia DR4, MLB lockout — all 2 Dec · Haaland's 100th goal,
Boca Copa win, CAF Awards — played 2 Dec.

Full sources, per-story, in [`NEWS-SOURCES.md`](NEWS-SOURCES.md).

## How to run

```sh
# Reproduce the front page (needs node + the shot tool's puppeteer-core):
node ~/workspace/shot-tool/shot-news-v3.mjs   # renders design/composition.html -> entry.png

# Hand the entry to the grader (writes out/entry.png by default):
MAKEFUN_OUTPUT_DIR=/path/to/out node main.ts
# or: node main.ts   (defaults to ./out/entry.png)
```

`main.ts` only copies `entry.png`: it verifies the PNG signature and the
1024×1024 dimensions, writes the same bytes out, and reads the output back
to confirm the copy is byte-for-byte identical. Two runs produce identical
output (verified: same sha256 both runs — see below).

## Verification (v3, 3 Dec 2026)

- `entry.png`: 1024×1024, **648,617 bytes**,
  sha256 `7499bda04c64776e5deac2269c3b2908ce33e00be83ad8e9a0333b77b39320c4`
  (identical across two `main.ts` runs).
- Render check: 0 broken images, 0 console errors, 0 page overflow, 0 card
  internal overflow; all 19 ALSO rows fit whole (0 truncated).
- Read at full size, at 300 px scale, and zoomed per scene (Kim train,
  2°C chart, map + pins). One real bug found and fixed: the 2°C chart's
  "2.0°C" / "NOV" labels were clipped by the image crop — the chart was
  redrawn at the exact display aspect (328×84) and re-verified.
- Static site (`~/workspace/news-image-20261203-v3-site/`, offline
  `index.html` + `entry.png`, zero external references) screenshotted at
  1280×720 and checked clean.

## Files

- `entry.png` — the front page, 1024×1024.
- `main.ts` — the grader entrypoint (copy + verify only).
- `NEWS-SOURCES.md` — all 32 stories with sources, the 25 dropped v2
  stories, and the rejected 1–2 Dec items.
- `design/composition.html` — the page source (offline, Georgia/Arial only).
- `design/scenes/` — 13 scenes (12 reused v2 JPGs re-encoded q82 + the new
  `hero-kim-train-v3.jpg`); raw generation kept in `design/scenes/raw/`.
- `design/svg/world-map-v3.svg` — redrawn map, 13 pins.
- `design/svg/temp-chart-2c.svg` — code-drawn November temperature chart.
- `design/assets-manifest.md` — asset inventory.
- `LICENSE` (MIT) and `.makefun/owner.json`.
