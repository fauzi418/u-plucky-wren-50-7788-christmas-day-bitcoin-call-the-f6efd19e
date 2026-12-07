#!/usr/bin/env python3
"""Write the Christmas Day Bitcoin call entry for the make.fun bounty.

The outlook is grounded in the 7 Dec 2026 tape: BTC near $47,100 after a
$40,953 weekend low, an AI/encryption scare that cut 20% since Thursday,
and a Fed hike priced for 9 Dec. The call commits to one headline price,
a range, a stated confidence, and the events that would prove it wrong.
"""

import os
from pathlib import Path

ENTRY = (
    "Christmas Day call: BTC $49,500, range $43,000-$56,000, 60% "
    "confidence. Why not lower: $40,953 held on the weekend and buyers "
    "already lifted it 7% to $47,100 by 7 Dec, so forced selling looks "
    "spent. Why not higher: NSA/tech warnings that AI can weaken key "
    "encryption cut 20% since Thursday, left BTC 38% below a month ago, "
    "and no fix for exposed old wallets can be deployed and trusted in "
    "18 days. Macro caps it too: ~91% odds the Fed hikes 25bp on 9 Dec "
    "to 4.00-4.25%. Wrong below $43k if a wallet exploit lands or the "
    "Fed turns hawkish for January; above $56k if the risk is "
    "ring-fenced and ETF buyers rush back."
)


def main() -> None:
    # Gate: /output/entry.txt must be 1-800 characters of UTF-8 text.
    if not 1 <= len(ENTRY) + 1 <= 800 or "Christmas Day" not in ENTRY:
        raise ValueError("entry must fit the gate and name the Christmas call")
    os.umask(0o022)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    temporary = output_dir / ".entry.txt.tmp"
    temporary.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(temporary, 0o644)
    os.replace(temporary, target)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
