#!/usr/bin/env python3
"""Print the cold brew concentrate formula and write it for the judge."""
import os
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    text = (here / "recipe.txt").read_text(encoding="utf-8").strip().splitlines()[0]
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "./output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
