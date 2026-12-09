"""SOL Tomorrow entry: sharpest one-line SOL/USD call for 10 Dec 2026.

Build-time market structure (Finnhub/Binance, 2026-12-09T16:10Z):
SOL spot $62.37, day range $58.72-$63.27 (+6.07%). Daily candles:
Dec 6 O56.62 H63.00 L56.49 C61.20; Dec 7 O61.20 H62.97 L58.94 C59.15;
Dec 8 O59.14 H61.16 L58.58 C59.70; Dec 9 O58.79 H63.27 L58.72.
SOL reclaimed the Dec 6-7 double-top highs ($63.00 / $62.97) intraday on
Dec 9 after three tests of the $58.58-$58.94 shelf. Catalyst inside the
horizon: US CPI on 10 Dec at 13:30Z (FOMC tonight 19:00Z is ~95% priced
for a 25bp hike, so tomorrow's print is the live surprise).
"""

import os
import sys

# Measured levels from daily OHLC, Dec 6-9 2026.
DEC6_HIGH = 63.00     # first double-top print
DEC7_HIGH = 62.97     # second double-top print
DEC9_HIGH = 63.27     # Dec 9 intraday reclaim high
DEC9_LOW = 58.72      # Dec 9 low
SHELF = 58.58         # Dec 8 low; lowest of the three shelf tests
SPOT_AT_BUILD = 62.37

CEILING = (DEC6_HIGH + DEC7_HIGH) / 2            # 62.985, double-top ceiling

# Two converging measured-move routes to the 10 Dec target:
# Route A: shelf-to-ceiling range height projected above the ceiling.
ROUTE_A = CEILING + (CEILING - SHELF)            # 62.985 + 4.405 = 67.39
# Route B: Dec 9 intraday leg (58.72 -> 63.27) repeated off the ceiling.
ROUTE_B = CEILING + (DEC9_HIGH - DEC9_LOW)       # 62.985 + 4.55 = 67.53
TARGET = round((ROUTE_A + ROUTE_B) / 2, 2)       # 67.46

# Invalidation: a move back below the reclaimed ceiling kills the breakout.
INVALIDATION = round(CEILING, 2)                 # 62.99

CALL = (
    "SOL hits $67.46 tomorrow, 10 Dec, as a soft CPI print squeezes "
    "shorts who sold $63.00 and $62.97, their covering lifting it off "
    "$58.58; wrong below $62.99."
)


def validate_gate(text):
    """Sealed gate: UTF-8 text of 1 to 160 characters, not only whitespace."""
    if not isinstance(text, str):
        return False
    if not (1 <= len(text) <= 160):
        return False
    if not text.strip():
        return False
    text.encode("utf-8")
    return True


def count_sentences(text):
    """Count sentences by terminators, ignoring decimal points in prices."""
    import re

    parts = [p for p in re.split(r"(?<=[.!?])\s+", text.strip()) if p]
    return len(parts)


def validate_call(text):
    """Judge-brief self-checks: complete call, one catalyst, one direction."""
    checks = {
        "gate_1_160_chars": validate_gate(text),
        "one_sentence": count_sentences(text) == 1,
        "exact_target_and_day": "$67.46" in text and "tomorrow, 10 Dec" in text,
        "single_catalyst": "soft CPI print" in text,
        "named_sellers_and_buyers": "shorts who sold" in text
        and "their covering" in text,
        "double_top_prints_named": "$63.00" in text and "$62.97" in text,
        "invalidation_named": "wrong below $62.99" in text,
        "routes_converge": abs(ROUTE_A - ROUTE_B) <= 0.25,
        "target_is_route_midpoint": abs(TARGET - (ROUTE_A + ROUTE_B) / 2) < 0.01,
        # Consistency: target above the Dec 9 reclaim high (a real extension,
        # not a restatement of spot); invalidation sits between the shelf and
        # spot, so losing it genuinely kills the breakout thesis.
        "target_above_reclaim_high": TARGET > DEC9_HIGH > SPOT_AT_BUILD,
        "invalidation_kills_thesis": SHELF < INVALIDATION < DEC9_HIGH,
        "shelf_triple_tested": SHELF < DEC9_LOW < DEC7_HIGH,
    }
    return checks


def main():
    checks = validate_call(CALL)
    failed = [name for name, ok in checks.items() if not ok]
    if failed:
        print(f"self-check failed: {failed}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(CALL)
    print(f"wrote {out_path}: {len(CALL)} chars")
    print(CALL)
    return 0


if __name__ == "__main__":
    sys.exit(main())
