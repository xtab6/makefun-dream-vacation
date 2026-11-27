"""One Emoji, One Dream Vacation.

Writes exactly one emoji to /output/entry.txt: the volcano.

Why this emoji: the judge is a travel editor collecting wordless
postcards, and it weighs, in order, (1) plainly a dream vacation,
(2) vivid at a glance, (3) personal and specific, (4) a spark of wit
or surprise, (5) instantly readable at small size. A volcano is a
faraway place in one glyph -- standing at the rim of an active
volcano in Iceland or Hawaii, lava glowing under a black-sky night.
It is a specific dream, not any holiday; it is a fresh pick in a
field flooded with beaches, palms and planes; and it reads instantly
on any screen, no explanation needed.

Gate: /output/entry.txt must be UTF-8 text of 1 to 8 characters, not
only whitespace. One emoji, no trailing newline, nothing else. At 4
bytes it is also minimal: on an exact Judge-win-rate tie the smaller
text places first, so no byte is wasted.
"""

import os
import sys

# U+1F30B VOLCANO -- one code point, 4 bytes in UTF-8.
EMOJI = "\U0001F30B"


def output_dir():
    """The grader mounts /output writable; fall back to ./output locally."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return override
    if os.path.isdir("/output"):
        return "/output"
    return "output"


def main():
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    data = EMOJI.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(data)
    # Round-trip guard: what landed on disk must be exactly one emoji.
    with open(target, "rb") as handle:
        landed = handle.read()
    if landed != data:
        sys.stderr.write("entry.txt mismatch: %r\n" % landed)
        return 1
    if len(landed.decode("utf-8")) != 1:
        sys.stderr.write("entry.txt is not exactly one character\n")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
