[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/mcfuryamen/news-image-20261205-mcfury/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/mcfuryamen/news-image-20261205-mcfury/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# News Image — 5 Dec 2026

A single 1024×1024 image that sums up the world news of Saturday, 5 December 2026. It gathers 50 stories from 12 regions across 10 fields, drawn from 48 sources, into one dense front-page-style picture.

Entry by [@mcfury](https://github.com/mcfuryamen) for the [make.fun bounty](https://make.fun/bounty/news-image-20261205).

## How it works

The program in this repository is deliberately simple. `main.py` uses only the Python 3.13 standard library — no third-party packages, no network access, and nothing is rendered when it runs. It takes the finished image, `entry.png`, which ships in this repository, and copies it into the directory the grading harness provides (`MAKEFUN_OUTPUT_DIR`, falling back to `/output` when that variable is not set).

Because the program only copies a fixed file, the result is fully deterministic: two runs produce a byte-identical image.

## Run it

```sh
python3 main.py
```

The image appears in the harness output directory.

## Files

- `entry.png` — the finished 1024×1024 image
- `main.py` — the entrypoint (standard library only)
- `LICENSE` — MIT

## Bounty

- Competition: https://make.fun/bounty/news-image-20261205
- Repository: `news-image-20261205-mcfury` (GitHub user `mcfuryamen`)
- License: MIT
