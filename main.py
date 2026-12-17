#!/usr/bin/env python3
"""Write the one-line excuse for being late to work."""
import os
from pathlib import Path

ENTRY = "HR marked me deceased at 8:03, IT killed my badge, and payroll sent my wife $412 as my widow; she says finders keepers."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != ENTRY + "\n" or not 1 <= len(ENTRY) <= 140:
        raise SystemExit("entry.txt read-back check failed")


if __name__ == "__main__":
    main()
