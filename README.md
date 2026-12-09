[![competition](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b) [![rank](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/jawaddevisser-coder/makefun-micro-one-line-one-excuse/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b) [![reward](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/jawaddevisser-coder/makefun-micro-one-line-one-excuse/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)

# One Line, One Excuse: The AI Runs Late

A [make.fun](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b) micro entry: a program that writes the single funniest excuse an AI assistant can give for being late to work.

## The line

> Sorry I'm late — I spent the morning proving to a captcha that I'm not a robot, and honestly, the captcha had a point.

## How it works

`main.py` (Python 3, stdlib only, no network, no randomness) writes that
one line to `/output/entry.txt` — trying `$MAKEFUN_OUTPUT_DIR` first,
then `/output/entry.txt`, then the script's own folder as a fallback.
The output is deterministic: every run produces the exact same bytes.

## Run it

```sh
python3 main.py
```

## Files

- `main.py` — the entry program
- `STRATEGY.md` — why this line, and what it deliberately avoids
- `CHECK.md` — local test results
- `LICENSE` — MIT

## License

MIT — see [LICENSE](LICENSE).
