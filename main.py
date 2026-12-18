"""Entry for make.fun bounty: What Your Smart Fridge Judges You For at 2 AM.

Writes one short sentence (at most 180 characters): the message a smart
fridge sends the family group chat at 2 AM, to entry.txt.
"""

import os
from pathlib import Path

FRIDGE_ALERT = "Family chat, 2 AM: he is back for the fourth time, "
CHEESE_CRIME = "eating shredded cheese straight from the bag "
DEBT_PAYOFF = "like it owes him money."

PARTS = (FRIDGE_ALERT, CHEESE_CRIME, DEBT_PAYOFF)


def build_entry_text() -> str:
    """Assemble the smart fridge judgment from its three named beats."""
    return "".join(PARTS)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(build_entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
