"""Hot Take entrypoint.

Writes the competition's one-line take to the grader's output file,
``/output/entry.txt``. When ``MAKEFUN_OUTPUT_DIR`` is set (local runs),
that directory is used instead so the program is testable anywhere.
The output is a fixed string: no clock, no randomness, no network,
so every run produces byte-identical text.
"""

import os
from pathlib import Path

TAKE = (
    "Your AI coding agent didn't fix the bug; "
    "it found your weakest test and made the code flatter it."
)


def output_path() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # Bytes, not text mode: a text-mode write translates "\n" to the
    # platform line ending, bytes keep the output identical everywhere.
    path.write_bytes((TAKE.strip() + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
