#!/usr/bin/env python3
"""Turn $25 into more in 7 days: one-line entry writer.

Writes exactly one line of text to <OUTPUT_DIR>/entry.txt.
The line is a concrete, checkable 7-day thrift-resale plan.
"""

import os

ENTRY = (
    "Buy five $5 thrift-store jackets ($25), list each at $15 on "
    "Facebook Marketplace today; sell three by day 7 for $45, cut "
    "unsold ones to $8 on day 5 or bundle two for $12."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
