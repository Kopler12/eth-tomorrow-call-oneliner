"""ETH Tomorrow: Sharpest Price Call Wins (make.fun).

Writes a single sharp ETH call for 10 Dec 2026 to /output/entry.txt:
one direction, one checkable catalyst, one exact invalidation level.
Stdlib only.
"""

import os

# Sharpness here means the call can be proven wrong by tomorrow's close, not just argued about.
ENTRY = (
    "SHORT ETH to $1,381.29 on Dec 10: daily RSI 29 and MACD still below its "
    "signal keep the 7-day slide going, so the $1,381.29 support breaks next. "
    "Wrong if ETH closes above $1,466.31."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
