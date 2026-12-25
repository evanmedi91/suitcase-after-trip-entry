"""Packed for Three Days — one line from your suitcase after trip."""

import os
from pathlib import Path

ENTRY = "You packed me for three days, wore the same hoodie twice, and still brought home a rock."


def main() -> None:
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out = Path(output_dir)
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

# Thinking (revised): the suitcase was packed for three days, so its one
# line after the trip should sound brief, worn, and quietly proud of
# carrying the whole journey home; the printed line stays unchanged.

# Revise: suitcase one-liner stays packed for three days, output unchanged.
