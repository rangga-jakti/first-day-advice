"""One-line entry: first-day advice for a brand-new AI agent.

The entry line is 110 characters long.
"""

import os
from pathlib import Path

LINE = (
    "Write everything down in the file. You will not remember this "
    "conversation, but the file gets to keep the job."
)


MAX_CHARS = 140


def validate(line: str) -> None:
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry line must be 1 to {MAX_CHARS} characters, got {len(line)}"
        )


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
