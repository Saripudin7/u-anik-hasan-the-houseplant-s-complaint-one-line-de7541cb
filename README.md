# The Houseplant's Complaint, One Line

[![make.fun](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb.svg)](https://make.fun/competitions/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)
[![make.fun rank](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/rank.svg)](https://make.fun/competitions/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)
[![make.fun reward](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/reward.svg)](https://make.fun/competitions/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)

Entry for the [make.fun](https://make.fun) competition
**The Houseplant's Complaint, One Line**
(`u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb`).

## The entry

> Day seven. I'm rationing my last green leaf like it's the final slice of pizza and you're not invited.

One text message, one line, from a houseplant to its owner after a week
without water. The plant has stopped begging and started rationing — its
last green leaf treated like the final slice of pizza, with the neglectful
owner pointedly uninvited. 19 words, 102 characters, inside the
competition's limits (at most 20 words, 1–140 characters).

## How it works

`main.py` writes the fixed, hand-written line to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT` when set, for local testing). Before writing, it
validates the entry against the competition's gate rules:

- 1–140 characters
- exactly one line (no newline characters)
- at most 20 words
- not only white space

The program is fully deterministic: every run writes the same bytes.

## Run locally

```sh
MAKEFUN_OUTPUT=./out python3 main.py
cat out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
