#!/usr/bin/env python3
"""Write the two-line reusable image prompt to the output directory."""

import os
from pathlib import Path

ENTRY = (
    "35mm candid of [subject], off-centre, overcast daylight, "
    "one white dandelion seed drifting in front\n"
    "One white dandelion seed in front\n"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
