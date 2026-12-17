#!/usr/bin/env python3
"""Leave the politest possible note on a gently smoking database."""

import os
from pathlib import Path

ENTRY = 'With deepest apologies and warmest regards, I have accidentally deleted production; tea is in the kitchen, and the restore point, mercifully, is from 09:14.'
GATE = 200


def deliver() -> Path:
    # The sealed gate counts characters, so refuse to ship an overlong text
    # rather than letting the grader cut the apology off before the tea.
    if not 1 <= len(ENTRY) <= GATE:
        raise SystemExit(f"entry is {len(ENTRY)} chars, gate is {GATE}")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    print(deliver().read_text(encoding="utf-8"), end="")
