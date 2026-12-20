#!/usr/bin/env python3
"""Write the one-line sick-day excuse entry to entry.txt in the output dir."""

import os
import shutil
import sys
from pathlib import Path

LINE = (
    "Boss, I'm so sick I asked Alexa at 6:47 to call in sick for me; "
    "she coughed twice, filed her own sick note, and now we're both off."
)


def output_dir() -> Path:
    if len(sys.argv) > 1 and sys.argv[1]:
        return Path(sys.argv[1])
    env = os.environ.get("OUTPUT_DIR")
    if env:
        return Path(env)
    return Path("/output")


def clear_contents(directory: Path) -> None:
    """Remove stale contents only; never remove the directory itself."""
    for child in directory.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()


def check_gate(line: str) -> None:
    """Fail loudly rather than emit an entry the gate would reject."""
    if not line.strip():
        raise ValueError("entry line is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry is {len(line)} chars; gate allows 1-160")
    line.encode("utf-8")  # raises if not encodable


def write_atomically(directory: Path, payload: bytes) -> Path:
    """Write via a temp file in the same dir, then rename over entry.txt.

    A crash mid-write can never leave a truncated entry behind, and the
    final file always lands with mode 0644 regardless of umask.
    """
    target = directory / "entry.txt"
    tmp = directory / ".entry.txt.tmp"
    with open(tmp, "wb") as handle:
        handle.write(payload)
        handle.flush()
        os.fsync(handle.fileno())
    os.chmod(tmp, 0o644)
    os.replace(tmp, target)
    return target


def main() -> int:
    check_gate(LINE)
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    clear_contents(directory)
    write_atomically(directory, (LINE + "\n").encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
