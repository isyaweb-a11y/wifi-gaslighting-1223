"""One word for this Wi-Fi speed, plus a short note.

The joke is the contradiction everyone knows: the signal icon shows
full bars, nothing actually loads, and the router sits there looking
pleased with itself. One topical word names that behaviour, and the
note paints the scene in six words.
"""

import os

WORD = "Gaslighting"
NOTE = "Full bars, no internet, router's smug."


def entry_text() -> str:
    # Brief limits, checked here so the entry can never drift past them:
    # one word, a note of at most eight words and 100 characters,
    # and the whole text inside 180 characters.
    assert " " not in WORD and WORD.isalpha()
    assert len(NOTE.split()) <= 8
    assert len(NOTE) <= 100
    text = f"{WORD}. {NOTE}"
    assert len(text) <= 180
    return text


def main() -> None:
    text = entry_text()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
