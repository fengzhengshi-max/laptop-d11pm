#!/usr/bin/env python3
"""Write the dying laptop's one-line last words to the entry file."""

from pathlib import Path

LINE = (
    "At 1%, tell my 47 tabs I loved them all"
    "—except the one playing music from nowhere since Tuesday."
)


def main() -> None:
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
