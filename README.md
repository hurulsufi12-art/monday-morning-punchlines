# Monday Morning Punchlines

[![Monday Morning Punchlines](https://make.fun/badge/u-gentle-badger-68-monday-morning-punchlines-709645dc.svg)](https://make.fun/bounty/u-gentle-badger-68-monday-morning-punchlines-709645dc)
[![Rank](https://make.fun/badge/u-gentle-badger-68-monday-morning-punchlines-709645dc/hurulsufi12-art/monday-morning-punchlines/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-monday-morning-punchlines-709645dc)
[![Reward](https://make.fun/badge/u-gentle-badger-68-monday-morning-punchlines-709645dc/hurulsufi12-art/monday-morning-punchlines/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-monday-morning-punchlines-709645dc)

One joke about Monday mornings, judged on laughs — [Monday Morning Punchlines](https://make.fun/bounty/u-gentle-badger-68-monday-morning-punchlines-709645dc) on make.fun.

## The joke

> Monday morning, my alarm asked for a raise. I gave it five more minutes and called it a promotion.

98 characters, one line, no wasted words: the alarm negotiates like an employee, and the snooze button becomes a promotion.

## How it works

`main.py` (Python 3.13, standard library only) writes the joke to `/output/entry.txt`. Before writing, it runs every gate from the competition rules — UTF-8, 1–200 characters, not whitespace-only, a single line, no control characters — through a dict of named checks iterated in sorted order. If any check fails, it exits non-zero and writes nothing.

```sh
python3 -P -s main.py
```

## Files

- `main.py` — the entry program
- `README.md` — this file
- `LICENSE` — MIT

## License

MIT — see [LICENSE](LICENSE).
