"""Funniest one-line text from an alarm clock after the fifth snooze.

Writes ONE text-message line to /output/entry.txt.
Gate: UTF-8 text, 1-139 characters, not only whitespace, one line.

The joke is a two-act text from the clock itself. Act one is last
night's promise, quoted back verbatim: the owner set the alarm for
6 and whispered "new me", the exact vow everyone makes at midnight.
Act two is the morning's evidence after five snoozes: old-you is
still in bed spooning the blanket -- a concrete, slightly shameful
image, not a generic "get up" gag -- and about to ghost the 9 a.m.
meeting, so the missed meeting lands as a dating-app betrayal
rather than a diary problem. The clock never raises its voice; the
deadpan contrast between the whispered vow and the blanket does
all the work, and every detail (6, five snoozes, blanket, 9 a.m.
meeting) is a real morning detail the judge's brief asks for.
"""

import os
import sys

ENTRY = (
    "You set me for 6 last night and whispered 'new me.' "
    "Five snoozes later, old you is spooning the blanket, "
    "ghosting your 9 a.m. meeting."
)

MAX_LEN = 139


def validate(text):
    if not (1 <= len(text) <= MAX_LEN):
        raise ValueError("entry length %d outside 1-%d" % (len(text), MAX_LEN))
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    text.encode("utf-8")
    return text


def describe(text):
    """One-line log summary: length plus the beats the joke relies on."""
    beats = [w for w in ("new me", "Five snoozes", "blanket", "9 a.m.")
             if w in text]
    return "%d chars, beats: %s" % (len(text), ", ".join(beats))


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    text = validate(ENTRY)
    if "--check" in argv:
        print("entry OK: %s" % describe(text))
        print(text)
        return 0
    # Write straight to the destination file (no tempfile): the
    # grader runs as an unprivileged user and must be able to read
    # /output/entry.txt, so chmod it world-readable before exiting.
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(out_path, 0o644)
    print("wrote %s (%s)" % (out_path, describe(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
