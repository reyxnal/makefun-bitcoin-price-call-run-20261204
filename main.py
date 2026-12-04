"""Write the selected BTC/USD forecast for make.fun.

The contest gate accepts UTF-8 text of 1 to 280 characters. The entry
names one price for 21:00 WIB on 5 December 2026 and the levels behind
that call.
"""

import os
import sys

FORECAST = (
    "BTC/USD: $54,800 at 21:00 WIB on 5 Dec 2026. "
    "Coinbase/Kraken near $52,040 after the 24h washout low $50,730 held; "
    "a relief move toward the $53,663 VWAP and $55,052 range midpoint fits, "
    "while a break under $50,730 invalidates it."
)


def acceptable(text):
    checks = (
        1 <= len(text) <= 280,
        text.strip() == text,
        "\n" not in text,
        "$54,800" in text,
        "21:00 WIB" in text,
        "5 Dec 2026" in text,
    )
    return all(checks)


def entry_path():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, "entry.txt")


def main():
    if not acceptable(FORECAST):
        print("forecast text failed local validation", file=sys.stderr)
        return 1
    with open(entry_path(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(FORECAST + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
