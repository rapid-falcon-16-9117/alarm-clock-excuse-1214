"""Emit the alarm clock's one-line excuse to entry.txt."""

import os
from pathlib import Path

EXCUSE = (
    "I did ring at 6:30, but after 1,204 mornings of being slapped into "
    "snooze, I finally took your 'five more minutes' as a binding contract."
)


def destination() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    folder = Path(configured) if configured else Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    # Self-check against the contest limit before writing anything.
    assert len(EXCUSE) <= 200, f"excuse is {len(EXCUSE)} chars, limit is 200"
    target = destination()
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    print(f"wrote {target}")


if __name__ == "__main__":
    main()
