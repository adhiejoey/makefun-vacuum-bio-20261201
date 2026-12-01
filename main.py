"""Copy the robot vacuum dating bio to the make.fun output directory.

Reads entry.txt from the repository root, checks the competition gate
(UTF-8 text, 1 to 160 characters, not only whitespace), and writes it
byte-identical to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Standard library only: os, sys, pathlib.
"""

import os
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent
ENTRY_FILE = REPO_ROOT / "entry.txt"

MAX_ENTRY_LENGTH = 160


def validate_entry(raw: bytes) -> str:
    """Decode and gate-check the entry bytes.

    Returns the decoded text, or raises ValueError with a specific
    message describing which part of the gate failed.
    """
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(f"entry.txt is not valid UTF-8: {exc}") from exc

    if len(text) < 1:
        raise ValueError("entry is empty, must be 1 to 160 characters")
    if len(text) > MAX_ENTRY_LENGTH:
        raise ValueError(
            f"entry is {len(text)} characters, "
            f"over the {MAX_ENTRY_LENGTH} character limit"
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    return text


def main() -> int:
    try:
        raw = ENTRY_FILE.read_bytes()
    except OSError as exc:
        print(f"error: cannot read {ENTRY_FILE}: {exc}", file=sys.stderr)
        return 1

    try:
        text = validate_entry(raw)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(raw)
    print(f"wrote {len(raw)} bytes to {output_dir / 'entry.txt'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
