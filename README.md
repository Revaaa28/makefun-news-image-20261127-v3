[![make.fun — news-image-20261127](https://make.fun/badge/news-image-20261127.svg?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Revaaa28/makefun-news-image-20261127-v3/rank.svg?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/reward.svg?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# The Friday Ledger — Friday 27 November 2026 in one image

A broadsheet front page that sums up the whole of Friday 27 November 2026's
world news in a single 1024×1024 image: **49 stories across 11 regions**,
every one of them dated to that Friday and sourced on the page.

On the page:

- a stat strip of the day's six biggest verified figures (155 drones,
  Brent at $96.57, 961,000 customers in the dark, CSI 300 +4.2%,
  a 65-of-130 parliament, a €45bn loan in limbo);
- a region bar whose counts match the story distribution exactly;
- a UTC timeline with an exact GMT time on all ten entries;
- three hero panels — Russia's 155-drone night over Ukraine, mines and
  missiles in the Gulf, and the Thanksgiving nor'easter blackout;
- eleven more pictured cards (14 pictured stories in all), each with a
  drawn scene, an honesty chip (REPORTED = wire-confirmed, CLAIM = one
  side's account) and its source;
- a dotted world map with the 14 pictured stories pinned by number;
- a DATE CHECK box naming the week's biggest stories that are *not*
  Friday's, with the day they actually belong to;
- an ALSO list carrying the remaining 35 stories, numbered 15–49.

Every story was checked against wire reporting (Reuters, AP, AFP, Xinhua,
AAP, Yonhap, UN News and national wires). `news-notes.md` documents each
story's source, the timeline's times, the date-check items and the
region bookkeeping.

## How it runs

- `draw.py` renders the poster with Pillow at 2× (2048×2048) and
  downscales to the committed `entry.png` (1024×1024, deterministic —
  repeated runs are byte-identical).
- `main.py` is the deliverable: Python 3.13, standard library only. It
  copies the committed `entry.png` to `/output/entry.png` byte for byte.

```sh
python3 main.py   # writes /output/entry.png
```

## License

MIT — see `LICENSE`.
