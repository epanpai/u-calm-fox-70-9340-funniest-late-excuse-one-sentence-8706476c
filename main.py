#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged — make.fun entry.

Writes one funny line (108 characters) to /output/entry.txt.

The joke: "Sorry I'm late — my GPS got into a shouting match with a
goose, lost, and now we're both in couples therapy." Three beats, each
more absurd than the last: a GPS arguing, with a goose, ending in
couples therapy — as if the GPS and the goose were a couple. The
punchline lands on the last two words, every word earns its place, no
stock excuse (no traffic, no broken alarm, no oversleeping), concrete
detail (GPS, goose) with a natural spoken rhythm ("Sorry I'm late —").

Standard library only. No network, no secrets, deterministic:
every run writes byte-identical output.
"""

import os
import sys

# The entry: one line, 108 characters. A GPS arguing with a goose is
# already absurd; losing the argument is funnier; "couples therapy"
# reframes the GPS and the goose as a couple and pays the whole joke
# off on the final words.
ENTRY = (
    "Sorry I'm late \u2014 my GPS got into a shouting match with a "
    "goose, lost, and now we're both in couples therapy."
)


def main() -> int:
    # Gate, mirroring the sealed scorer: UTF-8 text, 1-199 characters,
    # not only whitespace, a single line.
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if len(text) > 199:
        print(f"entry is {len(text)} characters, over the 199 limit",
              file=sys.stderr)
        return 1
    if any(ord(ch) < 0x20 and ch not in "\t" for ch in text):
        print("entry contains a control character", file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not encodable as UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")

    # Verify what was written, byte for byte, and that it is still
    # exactly one line (the trailing newline is the only one).
    with open(out_path, "rb") as f:
        written = f.read()
    if written != (text + "\n").encode("utf-8"):
        print("verification failed: entry.txt does not match", file=sys.stderr)
        return 1
    if written.count(b"\n") != 1:
        print("verification failed: entry.txt is not a single line",
              file=sys.stderr)
        return 1
    print(f"wrote {out_path}: {len(text)} characters")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
