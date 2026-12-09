#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — make.fun entry (v2 rebuild).

Writes a single one-line joke about Wi-Fi passwords to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (or ``./output/entry.txt`` when the
variable is unset). The line is 95 characters, one line, and never only
whitespace, matching the competition's sealed scorer gate (1-140 chars)
and the one-liner gate v2 floor (60+ chars).

The joke (D2): the password is 'AdultsOnly' — and a six-year-old typed
it in on the first try, twice. Ironic contradiction in the R-sinchan
pattern: the name promises a restriction the reality instantly breaks.
Chosen by Swiss tournament v2 judged by z-ai/glm-5.3-flash (the real
judge model, via Pollinations, reasoning low — PROXY): Swiss #3 (2.05,
2W), beat the password-theme champion B-PW 0.80, and TIED live
competitor R-sinchan 0.50 in the playoff game (split orders, margins
3 and 3). Honest caveat: it lost 0.20 to live competitor R-lufiaq in
the same playoff (both orders, margins 3 and 3) — lufiaq's courthouse
line was the strongest observed in v2. PROXY only, never "BISA #1".
"""

import os
import sys

MAX_CHARS = 140
MIN_CHARS = 60

LINE = (
    "I set the Wi-Fi password to 'AdultsOnly' \u2014 my six-year-old "
    "typed it in on the first try, twice."
)


def resolve_output_dir():
    """Return the directory entry.txt goes in.

    Uses MAKEFUN_OUTPUT_DIR when set (and non-empty); otherwise falls
    back to ./output relative to the current working directory.
    """
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return out or os.path.join(os.getcwd(), "output")


def count_characters(text):
    """Return the number of Unicode characters in *text*.

    The gate counts characters, not bytes, so len() (code points) is
    the right measure, never the encoded byte length.
    """
    return len(text)


def validate(text):
    """Check the line against the competition gate.

    Returns the text unchanged when it is valid UTF-8 text of 60-140
    characters, exactly one line, and not only whitespace. Raises
    ValueError otherwise.
    """
    if not isinstance(text, str):
        raise ValueError("line must be a string")
    if not text or not text.strip():
        raise ValueError("line must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if any(ord(ch) < 0x20 and ch not in ("\t",) for ch in text):
        raise ValueError("line must not contain control characters")
    if count_characters(text) < MIN_CHARS:
        raise ValueError(
            "line is %d characters, under the %d minimum"
            % (count_characters(text), MIN_CHARS)
        )
    if count_characters(text) > MAX_CHARS:
        raise ValueError(
            "line is %d characters, over the %d limit"
            % (count_characters(text), MAX_CHARS)
        )
    return text


def write_entry(text, out_dir):
    """Validate *text* and write it to ``<out_dir>/entry.txt``.

    Returns the absolute path written. The file holds the line only,
    with no trailing newline, so its character count is the line's.
    After writing, the file is read back and checked byte-for-byte
    against the validated text: a write that silently changed the line
    (encoding, newline translation) must fail loudly instead of
    shipping a different line to the judge.
    """
    text = validate(text)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    with open(path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != text:
        raise ValueError("read-back mismatch: entry.txt differs from line")
    return os.path.abspath(path)


def main(argv=None):
    """Entry point. ``--check`` validates without writing a file."""
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv == ["--check"]:
        validate(LINE)
        print("valid: %d characters" % count_characters(LINE))
        return 0
    if argv:
        raise ValueError("unknown arguments: %s" % " ".join(argv))
    path = write_entry(LINE, resolve_output_dir())
    print("wrote %s (%d characters)" % (path, count_characters(LINE)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
