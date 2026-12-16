"""Emit a single, original excuse for one more snooze."""

import os
from pathlib import Path

# The dream-meeting angle: specific, human, and hard to duplicate by accident.
EXCUSE = (
    "I hit snooze because my dream was mid-presentation, "
    "and I refuse to be the coworker who leaves early."
)


def output_file() -> Path:
    """Resolve the entry path, honouring the grader's output directory."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    assert 1 <= len(EXCUSE) <= 120 and "\n" not in EXCUSE
    output_file().write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
