[![make.fun · u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1.svg)](https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1)
[![rank](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/thanhvu261090/makefun-u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1)
[![reward](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/thanhvu261090/makefun-u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1)

# Who, Me? — Dog Pretending It Never Touched the Sofa Cushion

A single original square illustration (1024×1024 PNG) for the make.fun
bounty "One Image: Dog Pretending It Never Touched the Sofa Cushion".

A golden retriever sits bolt upright in the middle of the crime scene:
proud chest, paws neatly together, huge innocent eyes looking up and
away, brows raised, mouth shut in a tiny smug smile. Behind it, the
mustard sofa cushion has been ripped wide open, its stuffing erupting
across the teal sofa and drifting in clouds over the rug. The tells give
it away — a tuft of fluff sits on its head like a hat, another is stuck
right on its nose, and a scrap of torn cushion fabric is pinned under
one front paw. The intact cushion on the other side of the sofa and the
crooked picture frame complete the story. No text; the gag reads at a
glance, even as a thumbnail.

## How it works

`main.py` is a pure Python standard-library program (no Pillow, no
third-party packages). It draws the scene procedurally — ellipses,
polygons, rounded rectangles and puffy stuffing-cloud clusters — onto a
2× supersampled canvas, downsamples for anti-aliasing, and encodes the
PNG by hand with `struct` + `zlib`. The output is fully deterministic.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

This writes `entry.png` (exactly 1024×1024, well under 1 MiB) into
`$MAKEFUN_OUTPUT_DIR`, creating the directory if needed. If the variable
is unset it defaults to `/output`.

## License

MIT — see `LICENSE`.
