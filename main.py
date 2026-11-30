#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy entry.

Writes exactly one line to /output/entry.txt: a hotel review written
in a cat's voice, rating its human the way a guest rates a stay --
food, bed, staff and service, with the joke carried inside the line.
The closer is a pun only a cat could make -- "would shed here
again" -- with a second beat: the cat has already shed everywhere,
so the promise is also a confession.
"""

LINE = "Food: grey pellets, served late. Bed: the manager's lap, heavenly. Staff: one human I trained myself. Five stars \u2014 would shed here again, and I have."


def main() -> None:
    import os

    # Gate check, mirroring the scorer: 1-159 UTF-8 chars, not only
    # whitespace, exactly one line. Fail loudly instead of shipping
    # an entry the gate would refuse.
    text = LINE.strip()
    assert text and "\n" not in text, "entry must be exactly one line"
    assert 1 <= len(text) <= 159, "entry must be 1-159 characters"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
