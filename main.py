#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices — Sirius entry.

Writes one line, in the cat's own voice, to /output/entry.txt.

The joke, in one idea: the cat is a home-safety inspector filing its
report on its human's life. Career, sleep schedule and love life each
fail inspection in turn — and the punchline is pure cat: it is moving
out, but the sunny spot stays its own. 136 characters, inside the
199-character gate, and every word earns its place.
"""

LINE = (
    "Inspection complete: career unstable, sleep schedule condemned, "
    "love life a fire hazard \u2014 I'm moving out, but the sunny spot "
    "stays mine."
)


def main(argv):
    out = argv[1] if len(argv) > 1 else "/output/entry.txt"
    import os

    # Gate self-check: the sealed scorer wants 1-199 chars, one line.
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    import sys

    raise SystemExit(main(sys.argv))
