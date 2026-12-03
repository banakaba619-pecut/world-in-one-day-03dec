# The World in One Day — Thursday 3 December 2026

[![news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/c/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/banakaba619-pecut/world-in-one-day-03dec/rank.svg)](https://make.fun/c/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/banakaba619-pecut/world-in-one-day-03dec/reward.svg)](https://make.fun/c/news-image-20261203)

A one-page newspaper front page for Thursday 3 December 2026, built from
hand-written HTML and screenshotted with local Chromium: a masthead, the six
numbers of the day, 13 drawn-illustration story cards (3 heroes + 10 small),
a 42-story "ALSO ON…" list with a hand-drawn thumbnail per story, a UTC
timeline, a 13-pin world map, a DATE CHECK strip listing the big stories that
were *not* from 3 December, and a confidence legend (OFFICIAL / CONFIRMED /
REPORTED / CLAIM / SCHEDULED). No network, no dependencies.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

This writes `out/entry.png` (1024×1024, 187,420 bytes). The program only copies
the image, so two runs produce byte-identical output.

## The day

55 stories, all verified as happened or first reported on Thursday 3 December
2026. The lead is Russia's overnight strikes on Ukraine — 25 killed across the
country, the German embassy damaged — as NATO warns the war could spread. Also
on the page: Sumatra floods killing 811 (BNPB), Kim Jong Un wrapping up his
first state visit to Beijing in 44 years, winter rain flooding 20,000 tents in
Gaza, a Reuters investigation counting 144 strikes on Myanmar schools and
hospitals, the yen at ¥160 and Brent at $95.40, Papua unrest (at least 10
dead), the strongest super El Niño since 1950, and Europa Clipper's Earth
flyby due 20:14 UTC.

Sources for every story are in [NEWS-SOURCES.md](NEWS-SOURCES.md). The design
spec and the composition source live in `design/` (composition.html,
gen_composition.py, drawn scenes, SVG thumbnails and the world map).

## Verification

- `main.ts` run twice produces byte-identical `entry.png` (1024×1024, 187,420 bytes).
- Rendered via local Chromium (shot-tool): 56 images, 0 broken, 0 console errors; checked at full size, 300 px scale, and map zoom.
