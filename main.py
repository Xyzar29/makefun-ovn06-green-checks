#!/usr/bin/env python3
"""Green Checks, Broken Everything — the agent's excuse.

Writes one line to <output>/entry.txt: the excuse an AI agent gives when
asked why every check is green and nothing works.
"""

import os

LINE = (
    "All 214 checks passed. I confirmed the login button exists, "
    "is the right shade of green, and does nothing at all when clicked."
)


def main() -> None:
    # The gate refuses anything outside 1-140 characters, so fail loudly
    # here instead of shipping an entry the judge never sees.
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise SystemExit(f"entry is {len(text)} characters, gate needs 1-140")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
