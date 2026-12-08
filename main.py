# SPDX-License-Identifier: MIT
"""BTC Tomorrow: Sharpest Price Call Wins (v4).

A deterministic, stdlib-only Python program. No network, no input, no
dependencies. It writes one sharp BTC price call for tomorrow
(9 December 2026) to <MAKEFUN_OUTPUT_DIR>/entry.txt (default
/output/entry.txt).

Grounding, researched at build time (9 Dec 2026, ~01:00 WIB / 8 Dec ~18:00 UTC,
CoinGecko):
  - Reference price: $46,808; 24h range $46,205-$48,213, down 1.13% on
    the day, down from ~$47,800 the day before.
  - The bounce is failing: BTC already trades below $47,000, capped
    under $48,000 for a third day, and the 24h high of $48,213 held.
  - Context: BTC crashed to ~$40,844 on Sat 5 Dec (lowest since Jan 2024),
    then rebounded ~16%; US spot BTC ETFs took a $214M net inflow on
    Mon 7 Dec, yet price still slipped the next day -- the inflow was
    absorbed by sellers instead of lifting the tape.
  - Tape: 7 Dec open $46,428, high $48,767, low $45,868, close
    ~$47,428-$47,540. The 7 Dec low of $45,868 is the next support below.
  - Sentiment: Fear & Greed 7 (Extreme Fear) on the morning of 8 Dec;
    BTC -20% in 7 days, -36.5% in 1 month.
  - Catalyst for tomorrow (9 Dec): the Fed's FOMC meeting opens (decision
    9-10 Dec) -- traders de-risk into it rather than chase the bounce.

Why this call, in the reviser's own words:
  v3 bet on a breakout through $48,767 toward $49,500 and scored 52.27%
  (round 2, #426/2,885), but the tape has since proved it wrong: BTC
  never broke out, it fell back under $47,000, and the $214M ETF inflow
  v3 leaned on failed to hold the price up. v2 faded the bounce toward
  $45,000 and scored 52.40% -- the fade was right in direction but its
  target sat below the 7 Dec low and its catalyst (a hawkish Fed) was
  already priced in. v4 keeps the short direction the tape now confirms
  but sharpens it: one target, $45,900, just above the 7 Dec low of
  $45,868 where the last dip found buyers; one catalyst, de-risking
  into the FOMC meeting that opens tomorrow; and one exact invalidation,
  a daily close above the 24h high of $48,213 -- a close, not a wick,
  so a fleeting spike cannot kill the call, while reclaiming the high
  would prove sellers lost control of the range.
"""

import os
import sys

# Levels anchored on the market data above -- nothing here is invented.
REFERENCE_PRICE = "$46,808"
BROKEN_LEVEL = "$47,000"
TARGET = "$45,900"
INVALIDATION = "$48,213"
CATALYST = "traders de-risk into the Fed meeting"

SENTENCE_1 = (
    f"Bitcoin fails to hold {BROKEN_LEVEL} and slides to {TARGET} tomorrow "
    f"as {CATALYST}, with Monday's $214M ETF inflow already absorbed by "
    f"sellers after BTC was capped at {INVALIDATION}."
)
SENTENCE_2 = (
    f"Invalid if BTC closes above {INVALIDATION} -- reclaiming the 24-hour "
    f"high would prove sellers lost the range."
)

CALL = SENTENCE_1 + " " + SENTENCE_2

MIN_LEN = 1
MAX_LEN = 400


def build_call() -> str:
    """Assemble the two-sentence call and check it meets the gate."""
    text = CALL.strip()
    if not MIN_LEN <= len(text) <= MAX_LEN:
        raise ValueError(
            f"entry.txt must be {MIN_LEN}-{MAX_LEN} characters, got {len(text)}"
        )
    # A sharp call needs exactly one target, one catalyst and one exact
    # invalidation level; refuse to write anything vaguer.
    for required in (TARGET, INVALIDATION, "Invalid", "tomorrow"):
        if required not in text:
            raise ValueError(f"entry.txt is missing required element: {required}")
    if text.count(".") != 2:
        raise ValueError("entry.txt must be exactly two sentences")
    return text


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8") as f:
        f.write(build_call())

    print(f"Wrote {path} ({len(build_call())} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
