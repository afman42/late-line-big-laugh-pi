#!/usr/bin/env python3
"""make.fun entry for "Late Line, Big Laugh".

Writes a single chosen excuse line to <output dir>/entry.txt,
where the output dir defaults to the MAKEFUN_OUTPUT_DIR environment
variable (default /output).

Only the Python standard library is used. Deterministic output.
"""

import os

# The chosen winning excuse line: one single short line, no extra whitespace.
# On-subject late-for-work excuse with a sharp, believable twist.
ENTRY_TEXT = (
    "My calendar agreed with me, but my brain forgot to listen."
)


def main() -> None:
    # Self-check before writing: the hard gates the harness enforces.
    assert 1 <= len(ENTRY_TEXT) <= 140, "entry must be 1-140 characters"
    assert ENTRY_TEXT.strip() != "", "entry must not be only whitespace"
    assert "\n" not in ENTRY_TEXT, "entry must be a single line (no newline)"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
