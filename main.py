#!/usr/bin/env python3
"""Write one confessional line to the grader's output folder.

The competition gate accepts UTF-8 text of 1-140 characters in
/output/entry.txt (MAKEFUN_OUTPUT_DIR overrides the folder for local
grade runs). The line names the worst advice followed and its cost.
"""

import os
import shutil
from pathlib import Path

LINE = (
    "My dad said 'never pay a plumber when YouTube is free' — now our "
    "shower flushes, our toilet rains, and I bathe at the gym."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Clean only the contents; the grader mounts the folder itself.
    for child in output_dir.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
