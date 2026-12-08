#!/usr/bin/env python3
"""One packet, one genius upgrade: miso butter.

Writes the entry to entry.txt inside the output directory given by
OUTPUT_DIR (default /output). Standard library only, no network, no
secrets. The output directory itself is never removed or recreated --
files are only written inside it.
"""

import os

LINE = (
    "Melt a knob of miso butter into the broth and the packet turns "
    "silky, salty-sweet, and steaming like a Sapporo ramen bar at midnight."
)


def main():
    assert 1 <= len(LINE.strip()) <= 180, "line must be 1-180 chars"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
