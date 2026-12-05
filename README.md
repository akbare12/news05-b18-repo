# Saturday 5 December 2026 — The World in One Day

[![competition](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/akbare12/news05-b18-repo/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/akbare12/news05-b18-repo/reward.svg)](https://make.fun/bounty/news-image-20261205)

A 1024x1024 illustrated front page for Saturday 5 December 2026, family A
breadth layout: 36 numbered stories, 14 pictured scenes, three heroes with
WHY lines, a seven-number KPI strip, a schematic world map whose pins match
story numbers 1-14, status pills (CONFIRMED / REPORTED / CLAIM / 4 DEC) and
a two-line date check holding 4 December finals out of the leads.

`gen.py` renders `entry.png` with Pillow at build time. `main.py` uses only
the standard library and copies `entry.png` into `MAKEFUN_OUTPUT_DIR`
(default `out/entry.png`), so it runs in a read-only grader sandbox from any
working directory.
