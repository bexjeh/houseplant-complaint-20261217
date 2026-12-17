#!/usr/bin/env python3
"""Write the houseplant's one-line complaint to entry.txt."""

import os
from pathlib import Path

# The winning line: quiet guilt, wounded dignity, and a past-tense punchline.
TEXT = (
    "hi, it's me — your plant. seven days without water. i'm not mad. "
    "i've just started introducing myself as the late owner's houseplant. "
    "lovely person."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
