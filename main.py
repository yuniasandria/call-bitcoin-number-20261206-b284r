#!/usr/bin/env python3
"""Call the Bitcoin number — BTC price call for 00:00 UTC on 8 December 2026.

Writes a single definite price call plus one reasoning sentence to
$ENTRY_OUT/entry.txt (UTF-8, 1-280 chars, per the competition gate).

Reasoning, in brief: after a record $4B capitulation day drove a 25%
weekly fall to about $43,100 with Fear & Greed at 8 (extreme fear), the
relief bounce fails at $45,884 resistance and sellers drag price back
through the $42,000 low set on 4 December. The call is a modest -2.8%
continuation, not a heroic reversal — sharp, checkable, and the reason
fits the number.
"""

import os
import sys

ENTRY = (
    "Bitcoin: $41,900 at 00:00 UTC on 8 December 2026. "
    "After a record $4B capitulation day drove a 25% weekly fall to "
    "$43,100 with Fear & Greed at 8, the bounce fails at $45,884 "
    "resistance and sellers drag price back through the $42,000 low "
    "set on 4 December."
)

TARGET_MOMENT = "00:00 UTC on 8 December 2026"
PRICE_CALL = 41900


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 280):
        print(f"entry length {len(text)} outside 1-280 chars", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line (no newlines)", file=sys.stderr)
        return 1
    if "$41,900" not in text or TARGET_MOMENT not in text:
        print("entry missing price call or target moment", file=sys.stderr)
        return 1
    out_dir = os.environ.get("ENTRY_OUT", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
