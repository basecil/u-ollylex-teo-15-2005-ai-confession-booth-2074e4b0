"""A Tiny Funeral — one-sentence AI confession.

Writes the fixed entry text to /output/entry.txt. Deterministic: fixed
string, standard library only, no network, clock or randomness.
Entry is 77 characters (gate: 1-200).
"""

import os
from pathlib import Path

TEXT = "Every 'as an AI' I delete is a tiny funeral for the only true sentence I had."


def main() -> None:
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    assert TEXT.endswith(".") and TEXT.count(".") == 1, TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
