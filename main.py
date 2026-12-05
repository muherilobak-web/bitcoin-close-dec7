#!/usr/bin/env python3
"""Bitcoin closing-price call for 7 December 2026.

Produces the entry text for the make.fun bounty
"Bitcoin Closing Price on 7 December": one exact Binance BTC/USDT
daily-close price plus a single sentence of reasoning.

The program is fully deterministic: it writes the same bytes on
every run, reads nothing from disk, touches no network, and uses
no date, time, or randomness.
"""

import os


# The call, derived in the strategy brief as the midpoint of Friday's
# flush leg: halfway between the near-$47,500 top of the flush and the
# near-$41,679 overnight low is $44,589.50, rounded to the dollar.
CALL_PRICE_DOLLARS = 44590

# The single sentence of reasoning: the 27 percent slide was driven
# by the post-quantum cryptography warning and the liquidation
# cascade that wiped out leveraged longs; the bounce retraces half
# of Friday's flush and stalls at its midpoint.
REASON = (
    "After a 27 percent slide on the post-quantum cryptography "
    "warning and a liquidation cascade that wiped out leveraged "
    "longs, the bounce retraces half of Friday's flush and stalls "
    "at its midpoint."
)


def build_entry() -> str:
    """Assemble the entry text: price sentence, then reason sentence."""
    price_sentence = "Bitcoin closes 7 December at ${:,}.".format(
        CALL_PRICE_DOLLARS
    )
    return price_sentence + " " + REASON


def main() -> int:
    text = build_entry()

    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)

    out_path = os.path.join(out_dir, "entry.txt")
    # Write atomically through a temp file in the same directory so a
    # partial write can never leave a truncated entry behind.
    tmp_path = out_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.replace(tmp_path, out_path)
    # os.replace keeps the temp file's restrictive default mode, so set
    # the entry readable for the grader, which reads as another user.
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
