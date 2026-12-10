"""A letter to a friend after their first crypto mistake.

A friend waited three days to admit a first $214 loss. The letter
carries one lesson -- tell someone sooner -- and one promise: call me
before the next trade.
"""

import os

ENTRY = (
    "You waited three days to tell me. Three days of carrying your first "
    "$214 loss alone, rehearsing how stupid it sounds, while the shame "
    "kept charging interest.\n"
    "\n"
    "Tell someone sooner next time. A loss you hide keeps growing; a loss "
    "you tell someone stops the day you say it out loud. That $214 bought "
    "you two things: a lesson, and a person to call before the next trade.\n"
    "\n"
    "Call me before the next one, any hour. Just don't ask me if it'll "
    "bounce back. I don't know, and anyone who says they do is selling "
    "something."
)


def output_dir():
    """Return the output directory from the environment, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"


def validate_entry(text):
    """Raise ValueError unless text is non-blank, 1-700 chars, UTF-8."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be non-blank text")
    if not 1 <= len(text) <= 700:
        raise ValueError("entry must be 1-700 chars")
    text.encode("utf-8")


def validate_letter_shape(text):
    """Raise ValueError unless exactly 3 paragraphs, no list markers."""
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    if len(paragraphs) != 3:
        raise ValueError("letter must have exactly 3 paragraphs")
    for p in paragraphs:
        if p.startswith(("-", "*", "1.", "2.")):
            raise ValueError("letter paragraphs must not start with a list marker")


def main():
    validate_entry(ENTRY)
    validate_letter_shape(ENTRY)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    size = os.path.getsize(path)
    print("wrote %s (%d chars, %d bytes)" % (path, len(ENTRY), size))


if __name__ == "__main__":
    main()
