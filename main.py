#!/usr/bin/env python3
"""SOL lowest-price call for the next 24 hours.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (./output/entry.txt when
run locally without that variable): a single predicted lowest SOL price in
USD for the next 24 hours, plus a few words on why.

Stdlib only. Deterministic: the same line on every run, no network, no
clock, no randomness.
"""

import os

# Live market snapshot at build time (9 Dec 2026 ~11:30 WIB, CoinGecko):
# SOL $59.45, 24h range $58.68-$61.09, ~flat (-0.09% on the day).
# The call: the $58.68 support level has already been tapped twice in 24h
# and every bounce off it gets sold into, so the next dip cuts through it
# and the day's low prints just below, at $57.85.
ENTRY = (
    "SOL's 24h low: $57.85 \u2014 $58.68 support tapped twice and every "
    "bounce sold into, so the next leg down slices through it."
)


def main():
    # Fail loudly instead of shipping an invalid entry if the line ever
    # grows past the gate (1-180 characters).
    if not (1 <= len(ENTRY) <= 180):
        raise SystemExit(f"entry is {len(ENTRY)} chars, gate is 1-180")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
