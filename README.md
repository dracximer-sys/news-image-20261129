# The World Today — 29 November 2026

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/dracximer-sys/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/dracximer-sys/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

**Entry for the make.fun bounty "Sum up 29 November's world news in one image"**
(slug: `news-image-20261129` — $100 total, 50 places, closes 1 Dec 2026 07:00 WIB).

One 1024×1024 TV-news broadcast front page, built by **@drac-ximer**:

- **43 stories** that happened on, or were first reported on, **Sunday 29 November 2026** — Spain voting in its snap election, the M5.0 Los Angeles earthquake, Taiwan's final count (KMT 11, DPP 10) and the nuclear referendum passing at 62%, three days of Myanmar airstrikes killing about 60, 462 drones aimed at Moscow, and 38 more from every region. (Was 44: the Davis Cup final was removed 29 Nov evening — it was decided after this image was made, while DATE CHECK says it was excluded.)
- **THE DAY IN NUMBERS** — six figures from the day (462 drones; 62% Yes in Taiwan; 38.6m Spanish voters; the 5.0 LA quake; $13.1bn Black Friday online spend; 4.3% US Q3 growth).
- **A world map with 11 numbered pins** and a pin key, from Los Angeles to Taipei. Every pin sits at least 9 px from its neighbours.
- **A DATE CHECK box** naming stories deliberately left out (the Spain result, the Davis Cup final and Arsenal–Man City — all decided after this image was made; the unverified Riemann "solution" and IRGC tanker claims) — and noting the stories dated as they happened, not as 29 Nov (the LA quake 28 Nov; the Taiwan vote 28 Nov with the count ending 29 Nov; the Kunar blast 28 Nov).
- **Three real photos** from Wikimedia Commons in the top-story cards (see Photo sources below). No wire photos, no AI images.

## How it runs

```sh
python3 main.py
```

`main.py` is **Python 3, standard library only** — no network, no dependencies.
It writes the image to `$MAKEFUN_OUTPUT_DIR/entry.png` (falling back to
`/output/entry.png`, then to the script's own directory for local runs).
The front page is embedded as base64 in one line, so two runs produce
byte-identical output. A pure-stdlib fallback draws a minimal title page if
the embedded data ever failed to decode, so the program still exits 0.

## Build

The page was composed locally with Pillow (`render_29nov.py`, build-time only —
the graded program is stdlib-only) from research in `research/berita-29nov.md`,
verified against Ungated's 29 Nov briefing (80 sources), the Reuters news
schedule, BBC, CNN, AFP, The Guardian, Al Jazeera, DW, and the Taiwan Central
Election Commission count.

## Photo sources (Wikimedia Commons)

All three top-story photos are real photographs from Wikimedia Commons,
downloaded at build time into `photos/` and centre-cropped into the cards.
They are location/context photographs, not wire photos of the day's events.

| Card | File | Licence |
|---|---|---|
| 1 — Madrid | [Puerta del Sol - 01.jpg](https://commons.wikimedia.org/wiki/File:Puerta_del_Sol_-_01.jpg) | CC BY-SA 3.0 |
| 2 — Los Angeles | [Manhattan Beach Pier, California (40717413642).jpg](https://commons.wikimedia.org/wiki/File:Manhattan_Beach_Pier,_California_(40717413642).jpg) | CC BY-SA 2.0 |
| 3 — Taipei | [Taipei Skyline 2018.jpg](https://commons.wikimedia.org/wiki/File:Taipei_Skyline_2018.jpg) | CC BY-SA 4.0 |

## License

MIT — see [LICENSE](LICENSE).
