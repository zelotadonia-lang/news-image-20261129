# The World in One Day — Sunday, 29 November 2026

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![Rank](https://make.fun/badge/news-image-20261129/zelotadonia-lang/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![Reward](https://make.fun/badge/news-image-20261129/zelotadonia-lang/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

A one-page broadsheet front page summing up Sunday 29 November 2026 in a
single image: 40 dated stories from 10 regions and 15 fields, led by Spain's
snap general election. Drawn from scratch in this session with PIL and system
DejaVu fonts; every story was verified against news reported on 29 November
2026, and single-source claims are attributed in the image.

## Files

- `draw_entry.py` — draws `entry.png` (1024x1024, under 1 MiB). It asserts
  every text block fits its box; a block that does not fit fails the build
  instead of being silently cut.
- `entry.png` — the entry image.
- `main.ts` — Node 22, stdlib only: validates the PNG header and copies
  `entry.png` to the output directory.

## Run

```sh
python3 draw_entry.py entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see `LICENSE`.
