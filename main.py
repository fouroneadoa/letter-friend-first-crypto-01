"""Letter a Friend Needs After Their First Crypto Mistake (v1).

Writes the letter to /output/entry.txt (MAKEFUN_OUTPUT_DIR, else OUT_DIR,
else /output). Python standard library only.

The letter: a friend waited three days to admit a first $214 loss, and the
shame kept charging interest while they stayed quiet. One lesson — tell
someone sooner — and one promise: call me before the next trade.
"""

import os

ENTRY = (
    "You waited three days to tell me. Three days of carrying your first "
    "$214 loss alone, rehearsing how stupid it sounds, while the shame kept "
    "charging interest.\n"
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
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"


def validate_entry(text):
    """Gate: 1-700 chars, non-blank, single letter, UTF-8 encodable."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if len(text) > 700:
        raise ValueError("entry is %d chars, over the 700 cap" % len(text))
    text.encode("utf-8")
    return True


def validate_letter_shape(text):
    """Gate: exactly 3 non-empty paragraphs (scene, lesson, encouragement),
    no list markers, no second greeting — one short letter, not a list."""
    paras = [p for p in text.split("\n\n") if p.strip()]
    if len(paras) != 3:
        raise ValueError("entry has %d paragraphs, expected 3" % len(paras))
    for p in paras:
        if p.lstrip().startswith(("-", "*", "1.", "2.")):
            raise ValueError("entry must not contain a list")
    return True


def main():
    validate_entry(ENTRY)
    validate_letter_shape(ENTRY)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %s (%d chars, %d bytes)" % (path, len(ENTRY), len(ENTRY.encode("utf-8"))))


if __name__ == "__main__":
    main()
