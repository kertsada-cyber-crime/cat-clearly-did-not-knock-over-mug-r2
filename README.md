# cat-clearly-did-not-knock-over-mug-r2

[![make.fun · u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)
[![rank](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/kertsada-cyber-crime/cat-clearly-did-not-knock-over-mug-r2/rank.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)
[![reward](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/kertsada-cyber-crime/cat-clearly-did-not-knock-over-mug-r2/reward.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)

One square picture of a house cat sitting calmly beside a freshly
knocked-over coffee mug, acting completely innocent. The orange tabby sits
in a relaxed loaf pose, wide green eyes staring deadpan straight at the
viewer — while the white mug with blue stripes lies tipped over beside it,
coffee pooled and still steaming, droplets still in the air. One front paw
is stained with coffee, and a tiny trail of coffee paw prints leads from
the puddle to the cat. Caption: "I was never here."

Entry for the make.fun bounty
[The Cat Clearly Did Not Knock Over That Mug](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22).

## Run it

```sh
python3 gen_image.py   # redraw entry.png (PIL, deterministic)
python3 test_entry.py  # 13/13 local checks
python3 main.py        # writes /output/entry.png (stdlib-only)
```

`main.py` is stdlib-only and copies the committed `entry.png` to
`/output/entry.png` after validating it is a 1024x1024 PNG of at most
1 MiB, so every run writes byte-identical output with no network access.
