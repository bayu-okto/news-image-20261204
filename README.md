# news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/bayu-okto/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/bayu-okto/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One 1024x1024 newspaper front page — "THE WORLD TODAY" — summing up
Friday 4 December 2026 in six stories: 62 killed in unrest across
Indonesia's Papua region; a blast kills five at Russia's Sarov nuclear
arms research centre; a Gaza stabilisation force could enter within 30 to
60 days; Venezuela's Edmundo González returns from two years in exile;
Moscow presses a fake Macron–Burnham call transcript; and the EU disburses
€1.79 billion to shield Ukraine's skies. Every fact was checked against
same-day reporting (see SOURCES below). The image is drawn entirely in
code by `render.py` — no photographs, no copied artwork.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3 standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`) and checks the gate
limits on the way: PNG by its first bytes, at most 1 MiB, at most
1024x1024. Re-render the image with `python3 render.py` (needs Pillow and
the DejaVu fonts).

## SOURCES

Six main stories, all events of (or first reported on) 4 December 2026:

1. **Papua, Indonesia** — Police said Friday that 62 people have died in
   days of unrest across Papua, 39 of them in Wamena; 69 injured and
   11,111 displaced. AP / The Guardian / Reuters, 4 Dec 2026.
2. **Sarov, Russia** — Five staff were killed in a serious incident at the
   Russian Federal Nuclear Center in Sarov, about 400 km east of Moscow;
   a fire broke out, no fissile materials were present and radiation
   levels stayed normal. Reuters / BBC / AP, 4 Dec 2026.
3. **Gaza** — Board of Peace director-general Nickolay Mladenov told the AP
   on Friday that the international stabilisation force should enter Gaza
   in 30 to 60 days; Maj. Gen. Jasper Jeffers said Thursday that up to 500
   troops could deploy within 60 days, starting in Rafah. AP, 4 Dec 2026.
4. **Caracas, Venezuela** — Edmundo González, widely recognised as the
   winner of the July 2024 presidential election, returned from exile in
   Spain after more than two years, landing at Maiquetía airport on
   Thursday night to a hero's welcome. AP / AFP, 4 Dec 2026.
5. **Moscow** — Russia summoned the British and French ambassadors on
   Friday over a purported transcript of a Macron–Burnham call about
   prolonging the Ukraine war; London and Paris called it a fabrication
   and the Kremlin insisted it was authentic. AP / CNN / Le Monde,
   4 Dec 2026.
6. **Brussels** — The European Commission disbursed €1.79 billion to
   Ukraine on 4 December, the ninth payment under the €90 billion Ukraine
   Support Loan, for drones, ammunition and SAMP/T air defence systems.
   European Commission, 4 Dec 2026.

The day in brief: UN conference urges nuclear states to keep humans in
control of all weapons (AP); Philippine vice president testifies in her
impeachment trial (AP); Kim Jong Un returns home from a state visit to
China; Hezbollah supporters block Beirut roads (AP); shipping
carbon-price talks end with no deal, any price pushed to 2029 (Reuters);
Canadian pilot drops leaflets over Havana calling for free elections (AP).

---

<sub>Entered on [make.fun](https://make.fun/?ref=1v6q8dxq&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
