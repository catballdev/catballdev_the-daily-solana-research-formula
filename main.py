"""Entrypoint that emits the daily Solana research formula submission.

Reads ``line.txt`` relative to this script and deterministically writes its
exact bytes to ``entry.txt`` (mode ``0644``) inside ``MAKEFUN_OUTPUT_DIR``
(defaulting to ``/output``).
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to ``/output``."""
    # Treat an empty environment variable the same as unset.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy the formula from line.txt to entry.txt deterministically."""
    # Resolve relative to this file so evaluation from any CWD works.
    source_path = Path(__file__).resolve().parent / "line.txt"
    formula_bytes = source_path.read_bytes()

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(formula_bytes)
    # Ensure world-readable permissions regardless of container umask.
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
