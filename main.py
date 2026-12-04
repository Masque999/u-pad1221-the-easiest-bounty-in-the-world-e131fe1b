#!/usr/bin/env python3
"""Write exactly one word to $MAKEFUN_OUTPUT_DIR/entry.txt.

The word was chosen for the judge's brief: a single real word that
lands in one breath, carries a charge of calm golden light on its
own, and is not the obvious first word anyone reaches for.
"""

import os
from pathlib import Path

WORD = "halcyon"


def main() -> None:
    # Exactly one word, no trailing newline or extra whitespace:
    # the gate counts 1-280 characters and the judge reads it as-is.
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(WORD, encoding="utf-8")


if __name__ == "__main__":
    main()
