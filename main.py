"""Entry for make.fun bounty: What Your Smart Fridge Judges You For at 2 AM.

Writes one short sentence (at most 180 characters): the message a smart
fridge sends the family group chat at 2 AM, to entry.txt.
"""

import os
from pathlib import Path

ENTRY_TEXT = "Family chat, 2 AM: he is back for the fourth time, eating shredded cheese straight from the bag like it owes him money."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
