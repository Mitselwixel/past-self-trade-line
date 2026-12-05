# BUILD_LOG — past-self-trade-line

Bounty: "One Line to Your Past Self Before That Trade"
(`u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966`), $2, 3 paid places.
Deadline: 2026-12-06 09:25 UTC (16:25 WIB 6 Dec 2026).

## What was built

- `main.py` — standard-library-only Python. Writes exactly one line to
  `/output/entry.txt` (mode 0644) and asserts the gate first: one line,
  1–280 characters. No third-party imports (the grader runs bare Python),
  no chmod of `/output` itself.
- `README.md` — entry description with the three live make.fun badges.
- `LICENSE` — MIT.
- `owner.json` (+ `.makefun/owner.json`) — claim file naming the account wallet.

## The entry line

> Past me, don't open that 25x ETH long at $3,412: it liquidates at $3,280 in 40 minutes, and you'll spend the next month explaining it to your girlfriend.

153 characters / 153 bytes, one line, English, addressed to my past self
before one specific trade.

## Why this line

- Specific, not generic: one trade (25x ETH long), one entry price
  ($3,412), one liquidation price ($3,280), one time window (40 minutes).
- Sharpest by the judging order: it names the exact outcome, so it is the
  line most plausibly able to stop the trade.
- Painfully real: the cost is not just the liquidation, it is a month of
  explaining it to my girlfriend.
- Original: no SOL/DOGE/PEPE long, no "tap buy", no "put the phone down" —
  none of the phrasing of the existing submissions listed in the bounty.

## Verification (local, before commit)

- `python3 -c` length check: 153 chars / 153 bytes (target 120–180).
- `OUTPUT_DIR=/tmp/past-self-test python3 main.py` — wrote
  `/tmp/past-self-test/entry.txt`, single line, mode 0644, byte-identical
  to the line above.
- `git push` to Mitselwixel/past-self-trade-line; commit verified live
  via authenticated `gh api`.

## Not done here

Bundle and submit are NOT part of this build. The parent agent runs
bundle + submit top-level with `--keypair`.
