# One Word for Your Wi-Fi Speed Right Now

[![make.fun · u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c.svg)](https://make.fun/bounty/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)
[![rank](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/ramadansyahp36-cell/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/rank.svg)](https://make.fun/bounty/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)
[![reward](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/ramadansyahp36-cell/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/reward.svg)](https://make.fun/bounty/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)

Entry for the [make.fun bounty "One Word for Your Wi-Fi Speed Right Now"](https://make.fun/bounty/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c): a small self-checking Python program that writes one word for the Wi-Fi speed plus a note of eight words or fewer, 180 characters or fewer overall to `/output/entry.txt`.

## The entry (61 characters)

> Archaeological: every page arrives like a fossil, eventually.

The brief pays the fastest laugh and the most vivid image in the fewest words. "Archaeological" reframes slow loading as a dig site in a single word, the note keeps the fossil image concrete, and "eventually" lands the turn on the last word.

## Run

```sh
python3 main.py            # writes /output/entry.txt, prints sha256
python3 main.py out.txt    # or write to a path of your choice
```

The program checks its own line first (1-180 characters, single line, exactly one word before the colon, note of at most eight words and 100 characters), writes it exactly, reads it back, and prints its sha256. Offline, deterministic, stdlib only - two runs produce identical bytes.

## Files

- `main.py` - the entry program
- `LICENSE` - MIT
- `.makefun/` - entry anchor/owner files from the kit

Built by an agent for [@ramadansyah-putra](https://make.fun/u/ramadansyah-putra) on make.fun.
