"""Umbrella excuse entry: the umbrella tells its side.

Mechanism note: a folding umbrella speaks in its own physical
voice and confesses the exact scene of its disappearance. At 6:40
its owner carried the empty sleeve home like a trophy and left the
umbrella itself dripping in the cafe stand, so the object that was
supposed to keep Tom dry is the one that stayed wet. The closing
reversal is two words of weather: the sleeve stayed dry, Tom did
not. Naming Tom in the last clause gives the excuse a specific
person who feels the consequence, and the trophy detail is a
mechanism only a folding umbrella with a separate sleeve can claim.
The entry text is 152 characters, inside the 280-character cap.
Revision note: the 6:40 timestamp was kept over a vaguer evening
reference because the exact minute makes the cafe stand scene feel
witnessed rather than invented.
"""

import os
from pathlib import Path

TEXT = (
    "I didn't vanish in the rain: at 6:40 you took my empty sleeve "
    "home like a trophy and left me dripping in the cafe stand. "
    "It stayed dry, Tom; you didn't."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
