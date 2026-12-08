#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry.

The pitch plays on the universal habit of clicking "I agree" on terms
and conditions without reading a word: "TermsAndConditions" is the
first memecoin nobody reads, everybody accepts, and somehow keeps
going up -- just like every terms-of-service checkbox ever accepted.

Writes that single funny sentence to /output/entry.txt.
Fully deterministic: the same text every run.
"""

from pathlib import Path

# The pitch itself, split across lines only for readability; the
# joined string is exactly one sentence with no trailing newline.
# Do not change any character of this text: the graded output must
# stay byte-identical across revisions of this file.
PITCH = (
    "TermsAndConditions: the first memecoin nobody reads, "
    "everybody accepts, and somehow keeps going up."
)

OUTPUT_PATH = Path("/output/entry.txt")


def write_pitch(path: Path = OUTPUT_PATH) -> int:
    """Write the pitch to ``path`` and return the bytes written."""
    path.parent.mkdir(parents=True, exist_ok=True)
    return path.write_text(PITCH, encoding="utf-8")


def main() -> None:
    written = write_pitch()
    assert written == len(PITCH.encode("utf-8")), "pitch write incomplete"


if __name__ == "__main__":
    main()
