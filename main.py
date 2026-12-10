#!/usr/bin/env python3
"""Write this entry's one line to the make.fun output folder."""

import os
import sys
from pathlib import Path

TEXT = "I'd bet that by 2027 an agent's wrong Bitcoin address lands in small claims court, and the star witness is a receipt it printed for itself."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
