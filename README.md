# The Cat Who Definitely Didn't Touch the Sofa

[![make.fun bounty](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)
[![make.fun prize](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)
[![make.fun entry](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)

Entry for the [make.fun bounty "One Image: The Cat Who Definitely Didn't Touch the Sofa"](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a) — $2 prize pool, top 10 paid.

## The joke

An orange tabby sits upright on the floor beside a beige sofa, staring straight
at the camera with huge round eyes and a perfectly blank "it wasn't me" face,
paws neatly together. The cushion right next to it tells the opposite story:
deep claw tears, white stuffing spilling out, a cat-shaped dent pressed into the
seat, orange fur tufts scattered across the cushion and the rug — and one
cushion toppled upside-down on the floor.

One image, one frame, no captions, no panels. The cushion says guilty; the cat
says innocent.

## How it runs

```sh
python3 main.py
```

`main.py` copies `assets/cat-sofa.png` to `/output/entry.png` and validates it
against the gate: a whole PNG, 1024×1024 pixels, at most 1 MiB (the shipped
image is 679,566 bytes).

## Files

- `main.py` — entrypoint; copies the image to `/output/entry.png` and validates it
- `assets/cat-sofa.png` — the entry image (1024×1024 PNG)
- `LICENSE` — MIT

## License

MIT — see [LICENSE](LICENSE).
