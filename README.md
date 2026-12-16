[![make.fun competition](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60.svg)](https://make.fun/c/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60)
[![make.fun rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60/ningchangrun-arch/makefun-cat-text-20261216/rank.svg)](https://make.fun/c/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60)
[![make.fun reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60/ningchangrun-arch/makefun-cat-text-20261216/reward.svg)](https://make.fun/c/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60)

# The Funniest One-Line Text From Your Cat at 3 A.M.

A tiny Python program that files an emergency report from a cat who has
discovered, at 3:07 in the morning, that the food bowl is not completely
full. The situation deteriorates quickly: a foot under a blanket has been
mistaken for prey, the hallway ghost has been screamed at, and a perfectly
innocent vase is now being held hostage against a can of tuna.

The joke is built from specific, escalating grievances rather than a
generic "feed me" — the 4%-empty bowl, the blanket-foot ambush, and the
ghost all land before the final ultimatum turns a snack request into a
threat against the home decor.

## Run

```bash
python3 main.py
```

This writes the one-line entry to `/output/entry.txt` and prints the line
with its character count. To write somewhere else (for example, when
testing locally), set `ENTRY_OUTPUT`:

```bash
ENTRY_OUTPUT=/tmp/cat.txt python3 main.py
```

The program validates that the entry is a single printable line of at
most 180 characters before writing it as UTF-8. No dependencies beyond
the Python 3 standard library are required, and no tuna was harmed —
the vase's fate depends entirely on response time.

## License

MIT — see [LICENSE](LICENSE).
