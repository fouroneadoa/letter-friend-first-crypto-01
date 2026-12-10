"""A short letter to a friend who just lost money on their first crypto trade.

The program holds the letter as three plain paragraphs and writes it out as
entry.txt, after checking the text is the right length and shape. It uses
only the Python standard library, so it runs anywhere Python does.
"""

import os


# The three paragraphs of the letter, kept apart so each can be read alone.
PARA_1 = "You waited three days to tell me. Three days of carrying your first $214 loss alone, rehearsing how stupid it sounds, while the shame kept charging interest."

PARA_2 = "Tell someone sooner next time. A loss you hide keeps growing; a loss you tell someone stops the day you say it out loud. That $214 bought you two things: a lesson, and a person to call before the next trade."

PARA_3 = "Call me before the next one, any hour. Just don't ask me if it'll bounce back. I don't know, and anyone who says they do is selling something."

# Blank lines between paragraphs, as the letter is meant to be read.
LETTER = "\n\n".join([PARA_1, PARA_2, PARA_3])


def resolve_outdir():
    """Pick where entry.txt goes: MAKEFUN_OUTPUT_DIR wins, then OUT_DIR."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"


def check_limits(text):
    """Refuse text that is empty, too long, or cannot be stored as UTF-8."""
    if not text or not text.strip():
        raise ValueError("letter must not be blank")
    if not 1 <= len(text) <= 700:
        raise ValueError("letter must be between 1 and 700 characters")
    text.encode("utf-8")


def check_paragraphs(text):
    """Refuse text that is not exactly three plain paragraphs, no lists."""
    parts = text.split("\n\n")
    if len(parts) != 3:
        raise ValueError("letter must have exactly 3 paragraphs")
    for part in parts:
        if not part.strip():
            raise ValueError("letter must not contain an empty paragraph")
        if part.lstrip().startswith(("-", "*", "1.", "2.")):
            raise ValueError("paragraphs must not start with a list marker")


def run():
    """Validate the letter, then write it to entry.txt in the output dir."""
    check_limits(LETTER)
    check_paragraphs(LETTER)
    outdir = resolve_outdir()
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LETTER)
    size = len(LETTER.encode("utf-8"))
    print(f"wrote {path} ({len(LETTER)} chars, {size} bytes)")


if __name__ == "__main__":
    run()
