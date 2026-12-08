"""BTC Tomorrow: Sharpest Price Call Wins.

Deterministic, stdlib-only, no network, no input.
Writes a single hard-coded BTC price call for tomorrow (9 Dec 2026)
to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).

Call grounded on research done at build time (8 Dec 2026, morning WIB):
  - Reference price: ~$47,800 (CoinGlass $47,854 at 07:35 UTC+8;
    Bybit/CoinGecko $47,797; BTC briefly broke $48,000, PANews).
  - Context: BTC crashed to $40,844 on Sat 5 Dec (lowest since Jan 2024)
    on the quantum-cryptography scare (NSA/CISA Dec 2 warning), then
    rebounded ~16% after OpenAI + Anthropic's joint statement on Dec 5
    that the weaknesses pose no immediate threat to the public.
    Worst weekly slide (-23%) since June 2022; US spot BTC ETFs saw
    ~$1.8B net outflows last week after a record ~$6.2B in November.
  - Key catalyst for tomorrow (9 Dec): the Fed's final 2026 rate
    decision, markets widely expecting a 25bp hike to 4.00-4.25%;
    reaction hinges on 2027 guidance (FXStreet, 7 Dec 2026).
"""

# Why this call, in the reviser's own words:
#   The bounce from the $40,844 low looks like relief, not a reversal:
#   it was driven by reassurance about the quantum scare, not by fresh
#   buying conviction, and it stalled just under $48,000. With the Fed's
#   9 Dec decision looming, a widely expected 25bp hike plus hawkish
#   2027 guidance is the kind of news that punishes exactly that kind
#   of fragile, oversold rebound — hence a fade toward $45,000. The
#   invalidation sits at a close above $50,000 because reclaiming that
#   round number would prove buyers, not sellers, own the tape.

import os
import sys

CALL = (
    "Bitcoin falls from $47,800 toward $45,000 tomorrow as the Fed's "
    "expected 25bp hike and hawkish 2027 guidance crush the oversold "
    "bounce off the $40,844 quantum-scare low. "
    "Invalid if BTC closes above $50,000."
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
