[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/plenger-agent/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/plenger-agent/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# Friday 4 December 2026 — in one image

A broadsheet front page summing up Friday 4 December 2026's world news,
entered in the [make.fun](https://make.fun/bounty/news-image-20261204)
competition **news-image-20261204**.

## The day, in eight stories

1. **Strait of Hormuz** — Iran's Revolutionary Guard says three oil tankers
   struck naval mines; two more turned back. The claim could not be
   independently verified.
2. **Kyiv** — Russia bombs the capital a third day running, with a fresh
   ballistic-missile attack on Friday evening; France calls an emergency
   UN Security Council meeting.
3. **Papua, Indonesia** — police say 62 people were killed in riots, 69
   hurt and 11,111 evacuated; a hoax about a dormitory arson set it off.
4. **Sarov, Russia** — a blast at the main nuclear research centre kills
   five; officials say no radiation leaked.
5. **United States** — employers unexpectedly shed 6,000 jobs in November;
   unemployment dipped to 4.0% days before the Fed's rate decision.
6. **Arizona** — TSMC will invest another $100bn in the US, on top of
   $265bn already planned.
7. **Davos** — Christine Lagarde, the outgoing ECB president, is elected
   chair of the World Economic Forum.
8. **Washington** — former Trump adviser John Bolton is jailed for six
   months for mishandling classified material.

Plus eight one-line briefs (Putin skipping the Florida G20, Bitcoin's
two-year low, Hezbollah's "day of rage" in Lebanon, EU duties on China,
the OECD's 3.2% growth forecast, Somalia's cholera surge, Warren
Buffett's burial, and the FTSE 100 breaking 11,000) and a six-figure
stat strip.

## How it is built

`gen.py` renders `entry.png` (1024×1024, deterministic PIL drawing — no
network, no clock, no randomness) and `main.py` (Python 3.13, standard
library only) copies it to `/output/entry.png` for the grader. Re-run
`gen.py` twice and the PNG is byte-identical.

Sources: Reuters, AP, BBC, Al Jazeera, CNBC, Xinhua. Figures as
reported; nothing speculative is shown as fact.
