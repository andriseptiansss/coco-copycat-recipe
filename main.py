#!/usr/bin/env python3
"""Coco Mademoiselle copycat perfume recipe.

Writes one short inspired-by DIY recipe to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output). Original blend
from the public notes, not the commercial formula. 38 drops is
roughly 1.9 ml at about 20 drops per ml, topped to 10 ml.
"""

import os
from pathlib import Path

TEXT = (
    "inspired-by, not the real formula. makes 10ml. use a 10ml "
    "amber spray bottle and a pipette, oils from any soap-making "
    "shop. put the base in first, it stops the patchouli taking "
    "over: patchouli 4 drops, vetiver 2, vanilla 3, white musk 6. "
    "then the middle: May rose 5, jasmine 4, lychee fragrance "
    "oil 3. citrus last: Sicilian orange 6, bergamot 5. that's "
    "38 drops, "
    "roughly 1.9ml. top up with perfumer's alcohol, about 8ml, "
    "cap it, roll it between your palms 20 times. cupboard, dark, "
    "7 days, shake it when you remember. patch test 1 spray "
    "inside your elbow, wait a day. 2 sprays is plenty on me, "
    "3 gave my sister a headache in the car. keep off broken "
    "skin, out of eyes, away from flames. use it up in 6 months, "
    "the orange fades first."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 800 characters.
MIN_TEXT_LENGTH = 1
MAX_TEXT_LENGTH = 800


def validate_text(text: str) -> str:
    """Return text unchanged, or raise if it cannot be scored."""
    if not MIN_TEXT_LENGTH <= len(text) <= MAX_TEXT_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_TEXT_LENGTH}-{MAX_TEXT_LENGTH} "
            f"characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    return text


def main() -> None:
    validate_text(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
