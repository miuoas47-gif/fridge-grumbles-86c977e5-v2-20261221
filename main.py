#!/usr/bin/env python3
"""What the Fridge Grumbles at 2 AM — one cold complaint, one line.

Revision notes: the first draft had the fridge complaining about being
stared into, which is every fridge joke ever. This version gives it a
specific crime to witness — shredded cheese eaten by the handful in its
own light — and a colder sign-off: it keeps things cold, not secrets.
"""
import os
from pathlib import Path

LINE = (
    "2 a.m., door wide: you're eating shredded cheese by the handful "
    "in my light, like a crime scene. I keep things cold, not secrets."
)

# Competition gate: the whole entry.txt must be at most 139 characters,
# so the line itself (plus its trailing newline) has to fit inside that.
MAX_ENTRY_CHARS = 139


def render() -> str:
    entry = LINE + "\n"
    assert LINE.strip(), "entry must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    assert len(entry) <= MAX_ENTRY_CHARS, f"entry is {len(entry)} chars"
    return entry


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(render(), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
