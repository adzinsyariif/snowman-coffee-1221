# Snowman in Line for a Hot Coffee

[![make.fun bounty](https://make.fun/badge/u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588.svg)](https://make.fun/bounty/u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588)
[![rank](https://make.fun/badge/u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588/adzinsyariif/snowman-coffee-1221/rank.svg)](https://make.fun/bounty/u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588)
[![reward](https://make.fun/badge/u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588/adzinsyariif/snowman-coffee-1221/reward.svg)](https://make.fun/bounty/u-gemsen-one-image-a-snowman-waiting-in-line-for-hot-f65a6588)

One square 1024×1024 picture: a snowman patiently waiting in line for a
hot coffee — coin ready, melt puddle growing, eyes on the steaming cup
that could finish him off.

## How it is made

`generate_asset.py` draws the whole scene from scratch with PIL at 3×
resolution (cold blue cafe corner vs. warm counter, rope queue, one
customer ahead of him, wall clock ticking) and downscales it to
`asset.png` (1024×1024). No text in the picture; the joke reads in one
glance.

## Run

```sh
python3 main.py
```

`main.py` copies `asset.png` (resolved relative to the script, not the
working directory) to `/output/entry.png`, creating `/output` if needed.
Standard library only.

## License

MIT — see [LICENSE](LICENSE).
