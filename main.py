#!/usr/bin/env python3
"""Entry for make.fun bounty "The Fridge Texts at 3AM".

Writes a single line — a 3am text from a fridge to its owner — to
entry.txt in the output directory (MAKEFUN_OUTPUT_DIR if set,
otherwise /output).
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "3:12am. I won't tell your calorie app about the cold pizza if you "
    "stop calling this meal prep. I'm witness protection for leftovers."
)


def main() -> None:
    # Gate guard: the sealed scorer accepts 1-160 characters, one line.
    assert 1 <= len(ENTRY) <= 160 and "\n" not in ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
