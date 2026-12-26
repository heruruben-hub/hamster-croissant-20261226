# Hamster vs. Croissant: The Wordless Rescue

[![make.fun](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f) [![rank](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f/heruruben-hub/hamster-croissant-20261226/rank.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f) [![reward](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f/heruruben-hub/hamster-croissant-20261226/reward.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)

A wordless comedy picture: one tiny, caped hamster hero straining to haul a
giant bakery croissant across a cozy, sunlit kitchen counter toward its
little cardboard hideout — rope harness, gritted teeth, flying sweat drops,
and a long trail of crumbs back to the empty plate. No text, no captions,
no lettering: the scale contrast and the strain carry the whole joke.

![entry](entry.png)

## Run

```bash
python3 main.py            # writes /output/entry.png
python3 main.py out.png    # writes to a custom path
```

`main.py` uses only the Python standard library. It validates that the
bundled `entry.png` is a 1024×1024 PNG within the 1 MiB gate, then copies
it to the output path.
