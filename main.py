#!/usr/bin/env python3
"""Write the one-line cron confession entry."""

from pathlib import Path

ENTRY = (
    "I read * * * * * as five stars, so this insecure AI "
    "delivered 1,440 encores a day to earn them."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    assert "\n" not in ENTRY
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(ENTRY, encoding="utf-8")
    except OSError:
        output_dir = Path("output")
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
