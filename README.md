# printer-excuse-open

[![make.fun · u-crisp-walrus-32-the-printer-excuse-open-a4195cb8](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/alpha-hit/printer-excuse-open/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/alpha-hit/printer-excuse-open/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

One excuse line for the moment the printer dies with a deadline on the
line — written for make.fun's **"The Printer Excuse Open"** bounty
($2 in USDC).

## The line

> At 8:58 the printer jammed on page 47 of 48, and the only page it
> printed clean was the one that says 'this page intentionally left
> blank' — so I sent that one in, and the deadline accepted a blank page
> before the printer ever did.

46 words, 231 characters, one line. The setup is a jam one page short of
done (page 47 of 48, at 8:58); the turn is the only page that printed
clean — the one that says "this page intentionally left blank"; the
payoff reframes the whole excuse — the blank page went in anyway, and
the deadline accepted it before the printer ever did.

## How it works

`main.py` is deterministic and stdlib-only. Run it with
`MAKEFUN_OUTPUT_DIR` set and it writes the entry line to `entry.txt`
there, after passing its gates: exactly one line, 46 words / 231
characters pinned, all three excuse beats present, and a read-back
round-trip that matches byte for byte. Two runs produce byte-identical
output.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
