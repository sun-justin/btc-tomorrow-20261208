# SPDX-License-Identifier: MIT
"""BTC Tomorrow: Sharpest Price Call Wins (v3).

Deterministic, stdlib-only, no network, no input.
Writes a single hard-coded BTC price call for tomorrow (9 Dec 2026)
to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).

Call grounded on research done at build time (8 Dec 2026, ~19:00 WIB):
  - Reference price: ~$47,800-$47,870; 24h range $46,159-$48,702,
    consolidating under $48,000 ahead of the Fed decision.
  - Context: BTC crashed to ~$40,844 on Sat 5 Dec (lowest since Jan 2024)
    on the quantum-cryptography scare (NSA/CISA warning of 2 Dec), then
    rebounded ~16% after OpenAI + Anthropic's joint statement on 5 Dec.
  - Flow: US spot BTC ETFs took a $214M net inflow on Mon 7 Dec -- the
    first net inflow since Wednesday -- the first sign of support for
    the recovery.
  - Tape: 7 Dec open $46,428, high $48,767, low $45,868, close
    ~$47,428-$47,540; 8 Dec open ~$47,428, high ~$48,058, low ~$46,550.
    Two days capped under $48,000, with $46,000-$46,550 holding as the
    post-crash base.
  - Sentiment: Fear & Greed 7 (Extreme Fear) on the morning of 8 Dec;
    BTC -20% in 7 days, -36.5% in 1 month.
"""

# Why this call, in the reviser's own words:
#   v2 faded the bounce toward $45,000 on a hawkish Fed and scored only
#   52.40% (round 1 #1003/2489): the market has already priced the hike,
#   and the fade thesis ignored the new flow. The tape since then says
#   the downside is floored, not open: the $46,000 area held twice (24h
#   low $46,159, 8 Dec low $46,550) and Monday brought the first ETF net
#   inflow since Wednesday ($214M). With the Fed decision tomorrow
#   resolving two days of consolidation pinned under $48,000, the path
#   of least resistance is up through the 7 Dec high of $48,767 toward
#   $49,500 -- so the call names that exact breakout level as the path,
#   not just a direction. The invalidation sits at a close below $46,000
#   because losing the level that held twice would prove the base -- and
#   the inflow story with it -- is broken.

import os
import sys

CALL = (
    "Bitcoin pushes through $48,767 toward $49,500 tomorrow as the Fed "
    "decision ends two days of consolidation under $48,000, with "
    "Monday's $214M ETF inflow -- the first net inflow since "
    "Wednesday -- holding the post-crash base. "
    "Invalid if BTC closes below $46,000."
)

MIN_LEN = 1
MAX_LEN = 400


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    text = CALL.strip()
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        raise ValueError(
            f"entry.txt must be {MIN_LEN}-{MAX_LEN} characters, "
            f"got {len(text)}"
        )
    # A sharp call must state its own invalidation and name a price
    # level; refuse to write an entry that lacks either.
    if "Invalid" not in text or "$" not in text:
        raise ValueError("entry.txt must contain an invalidation and a price level")

    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"Wrote {path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
