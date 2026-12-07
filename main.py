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
    "BTC is near $47,100 on 7 Dec, up 7% after a weekend low of $40,953, "
    "weakest since Jan 2024, 38% below a month ago. The break has a named "
    "cause: NSA/tech warnings that AI can weaken key encryption knocked 20% "
    "off BTC since Thursday; old wallets, not the chain, are exposed. That "
    "overhang cannot clear in 18 days: no fix can be deployed and trusted by "
    "Christmas. Macro tightens too: markets price ~91% odds the Fed hikes "
    "25bp on 9 Dec to 4.00-4.25%, January a live risk. Yet $41,000 held and "
    "buyers lifted price $6,000, so forced selling looks spent unless "
    "headlines worsen. Call: $49,500 on Christmas Day, range "
    "$43,000-$56,000, 60% confidence. Wrong below $43k if a wallet exploit "
    "lands or the Fed signals 50bp/January tightening; above $56k if NSA "
    "rules ring-fence the risk and ETF buyers return."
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
