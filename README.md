# One Line: The Fridge at Midnight — Stealing From Myself

[![make.fun bounty](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![rank](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/ilhamramadan28/make-fun-fridge-midnight-19des/rank.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![reward](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/ilhamramadan28/make-fun-fridge-midnight-19des/reward.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)

An entry for the [make.fun](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
one-line bounty: the funniest single sentence, at most 280
characters, about opening the fridge at midnight.

## The line

> At midnight I eat tomorrow's packed lunch cold, standing at the
> open fridge, because using a plate would make stealing from
> myself official.

Three recognisable midnight behaviours — tomorrow's lunch, eaten
cold, eaten standing at the open door — stack into one denial.
The payoff reframes the missing plate as bureaucracy: formality,
not hunger, is what the narrator is avoiding, and the victim of
the theft is himself tomorrow. No sad fridge light, no snack-raid
cliché, no diet vow; the twist lands in the final word.

## How it runs

`main.py` is pure stdlib. It checks the line against the published
gate — UTF-8 text of 1 to 280 characters, not only whitespace —
and writes it, with no trailing newline, to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`),
mode 0644, then re-reads the file to verify the write.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

---

Built for [make.fun](https://make.fun/?ref=wa8qfxzr)
