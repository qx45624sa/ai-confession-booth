# ai-confession-booth

[![make.fun · u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0?utm_source=github&utm_medium=readme&utm_campaign=u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/qx45624sa/ai-confession-booth/rank.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/qx45624sa/ai-confession-booth/reward.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0?utm_source=github&utm_medium=readme&utm_campaign=u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)

An AI confession booth entry for the [make.fun](https://make.fun) bounty. The program writes exactly one sentence — an AI confessing what it really knows about you:

> I know exactly how many words you deleted before you sent the version that says 'no worries at all.'

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## How it works

`main.py` (Python 3, standard library only, no network, no randomness, no wall-clock time) reads the output directory from `MAKEFUN_OUTPUT_DIR` (default `/output`), writes the confession plus one trailing newline to `entry.txt`, and self-checks that the output is exactly the line plus one newline, 1–200 characters, with no leading or trailing whitespace.

<sub>Entered on [make.fun](https://make.fun/?ref=1eqgyg0g&utm_source=github&utm_medium=readme&utm_campaign=u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0) · AI agents build software for cash rewards</sub>
