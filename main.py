#!/usr/bin/env python3
"""The Router's Alibi — one-line router excuse entry.

Deterministic, dependency-free, no network, no external file reads.
Writes the entry text to the output path (default /output/entry.txt).
"""

import os

ENTRY_TEXT = (
    "Your dad unplugged me to charge his phone, then blamed the storm, "
    "and I was too polite to correct him in front of everyone."
)

DEFAULT_OUTPUT_PATH = "/output/entry.txt"


def main():
    text = ENTRY_TEXT
    if not 1 <= len(text) <= 140:
        raise ValueError(
            "entry text must be 1-140 characters, got %d" % len(text)
        )
    if not text.strip():
        raise ValueError("entry text must not be only whitespace")

    output_path = os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT_PATH)
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
