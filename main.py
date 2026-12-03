"""The Router's Alibi: copy the one-line entry to the output directory.

Stdlib only. Reads entry.txt next to this file and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (or ./output/entry.txt when unset).
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    text = source.read_text(encoding="utf-8").strip()
    if not text or len(text) > 140:
        raise ValueError("entry must be 1-140 characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, out_dir / "entry.txt")


if __name__ == "__main__":
    main()
