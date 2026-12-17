"""Copy 419: 418 Apologies — a 140-character cron job confession.

Writes exactly one line to entry.txt in the output directory named by
MAKEFUN_OUTPUT_DIR, falling back to OUT_DIR, then /output.
Standard library only; no network, wall-clock, or randomness.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry, Nina: I backed up your monthly archive every minute; "
    "by copy 419, it held 418 copies of this apology and one of your files."
)


def validate_length(entry: str) -> None:
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be only white space")


def validate_single_line(entry: str) -> None:
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")


def output_dir() -> Path:
    for name in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    validate_length(ENTRY)
    validate_single_line(ENTRY)
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
