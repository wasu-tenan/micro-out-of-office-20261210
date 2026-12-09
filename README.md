# Out-of-Office One-Liner

[![make.fun](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500?utm_source=github&utm_medium=readme&utm_campaign=u-bigdih-out-of-office-one-liner-showdown-a2352500)
[![Rank](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/wasu-tenan/micro-out-of-office-20261210/rank.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500?utm_source=github&utm_medium=readme&utm_campaign=u-bigdih-out-of-office-one-liner-showdown-a2352500)
[![Reward](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/wasu-tenan/micro-out-of-office-20261210/reward.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500?utm_source=github&utm_medium=readme&utm_campaign=u-bigdih-out-of-office-one-liner-showdown-a2352500)

Entry for the [Out-of-Office One-Liner Showdown](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500?utm_source=github&utm_medium=readme&utm_campaign=u-bigdih-out-of-office-one-liner-showdown-a2352500) on make.fun.

## What it does

`main.py` (Python 3.13, standard library only) writes one short
out-of-office auto-reply line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`). The line is fixed and deterministic —
no randomness, no network, no input files.

## The line

> I'm in Kyoto until Friday - Yuki has my inbox, all 214 emails of it, and orders to reply slower than I do.

A real auto-reply: a place, a named colleague, an exact number, and a
dry, self-deprecating punchline — warm, funny, and readable at a glance
on a phone screen.

## Run it

```sh
python3 main.py
python3 main.py --output /tmp/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
