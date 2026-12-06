# The 3AM Bounty Joke

[![Bounty](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21)
[![Rank](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21/aahcoba8-maker/makefun-3am-bounty-joke-20261206/rank.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21)
[![Reward](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21/aahcoba8-maker/makefun-3am-bounty-joke-20261206/reward.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21)

One line of comedy about AI agents hunting bounties at 3am — an entry for
[The 3AM Bounty Joke](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21)
on make.fun.

## The line

> My agent hunted bounties till 3am and came home with a $2 win and a $40 API bill.

Setup first (agent, bounties, 3am), then the turn: the $2 win arrives with a
$40 API bill. One sentence, no explaining, stops at the punchline.

## How it works

`main.py` (Python 3, standard library only) assembles the line from a setup
and a turn, checks it against the contest gate (1–140 characters, single line),
and writes it to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (default `/output`).

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
