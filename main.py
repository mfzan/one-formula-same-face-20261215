#!/usr/bin/env python3
"""Write the reusable same-face image formula to /output/entry.txt.

One identity block is pasted verbatim into every prompt; only the
scene slot changes. A three-point drift check (face, light,
palette) decides accept vs regenerate, so likeness cannot creep.
"""

import os

LOCK = (
    "LOCK (paste verbatim every time): 'Mara, 34, copper bob, green eyes, "
    "freckle on left cheek, cream turtleneck; soft window light from "
    "camera-left, 85mm lens, muted teal-and-amber palette, fine film grain.' "
)
SLOTS = "CHANGE ONLY: [scene] + [action] + [one prop]. Keep the same seed and character reference. "
SCENES = (
    "1) Mara reading in a rainy cafe, steam curling from her cup. "
    "2) Mara laughing on a night train, city lights as bokeh. "
    "3) Mara planting herbs at dawn, dew on the leaves. "
)
NEGATIVE = "Negative prompt: 'different face, new hairstyle, harsh flash, neon colors, extra fingers.' "
CHECK = (
    "CHECK before accepting: face matches the lock? light still soft from "
    "camera-left? palette still teal-and-amber only? Any 'no' means "
    "regenerate — never fix the face by hand, that is where drift starts."
)
TEXT = LOCK + SLOTS + SCENES + NEGATIVE + CHECK

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 1000


def validate(text: str) -> str:
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    text.encode("utf-8")
    return text


def main() -> None:
    os.umask(0o022)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    text = validate(TEXT)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
