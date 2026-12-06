#!/usr/bin/env python3
# ETH Tomorrow: Sharpest Price Call Wins $3 — one-liner entry for make.fun (program/v1).
# Deterministic: writes the exact entry text to /output/entry.txt.
# Stdlib only, no network, no clock, no randomness, no file reads.
# Entry text is the approved answer, written verbatim (no trailing newline).
import os

ENTRY = "ETH $1,428 tomorrow. Thesis: the Dec 5 flush to $1,243 cleared leveraged longs, buyers stepped in across the $1,243–$1,312 zone, and ETH is basing above it while BTC stabilises near $44k — the bounce has a floor, so the next leg tests the $1,424 resistance. Wrong if: daily close below $1,312."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
