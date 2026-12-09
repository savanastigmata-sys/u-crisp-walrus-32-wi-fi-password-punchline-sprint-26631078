"""Wi-Fi Password Punchline Sprint — entry v3 (E5).

Writes one Wi-Fi-password one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt). Stdlib only, no network, deterministic:
same bytes on every run. The entry is written with no trailing newline,
so entry.txt holds exactly the 116-character joke.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

JOKE = (
    "My Wi-Fi password is still my ex's birthday \u2014 three years on, "
    "I type it every morning and the router never asks why."
)

GATE_MIN = 1
GATE_MAX = 140


def check_entry(text):
    """Refuse anything the sealed scorer would reject."""
    if not isinstance(text, str):
        raise SystemExit("entry must be text")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not (GATE_MIN <= len(text) <= GATE_MAX):
        raise SystemExit(
            "entry is %d characters, gate is %d-%d" % (len(text), GATE_MIN, GATE_MAX)
        )
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")


def main():
    check_entry(JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    # Atomic write: the grader must never catch a half-written entry.
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)
    os.replace(tmp, target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
