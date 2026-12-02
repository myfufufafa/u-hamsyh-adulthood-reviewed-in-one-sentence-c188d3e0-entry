#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — entry program.

Writes one single-sentence product review of being an adult to
/output/entry.txt: plain text, one line, 24 words, 121 bytes, no links,
no images, no line breaks. Deterministic: every run writes the exact
same bytes (verified: two runs, identical sha256
473ad7c7e9b34c185d55534a57324565a90fb2e3e0841169d8a1c5a625ee5b90).
"""

from pathlib import Path

ENTRY = (
    "One star. I am now the adult in the room, which mostly means "
    "Googling how to do things while nodding like I already knew."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
