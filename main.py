"""make.fun entry: Famous Last Words Before Prod Breaks.

A one-line entry for the 'Famous Last Words Before Prod Breaks' bounty.
The program writes the final line to entry.txt in the output directory.
The line is 86 characters long, within the 1-140 character gate.
"""

import os
from pathlib import Path

LINE = "I skipped the backup — the agent assured me it had read the rollback docs 'in spirit.'"


def main() -> None:
    output_dir = Path(
        os.environ.get(
            "MAKEFUN_OUTPUT_DIR",
            Path(__file__).resolve().parent / "output",
        )
    ).expanduser()
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
