"""Write first day advice for a brand-new AI agent.

Deterministic, standard library only: no network, no files read, no clock.
Writes exactly one line of advice of 104 characters to <output>/entry.txt
with no trailing newline.
"""

import os
from pathlib import Path

LINE = (
    "Ask what done looks like before you start, and check your work "
    "against it before you say it is finished."
)

# The sealed gate accepts 1 to 140 characters. Fail loudly here rather
# than shipping a line the gate would refuse. The line is 104 characters:
# ask what done looks like first, then check the work against it.
if not 1 <= len(LINE) <= 140:
    raise ValueError(f"entry line is {len(LINE)} characters, must be 1-140")


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
