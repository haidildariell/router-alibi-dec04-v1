"""The Router's Alibi - make.fun one-line entry.

The joke: a home router gives its alibi for the household Wi-Fi outage.
Dad unplugged it to charge his phone, blamed the storm, and the router
was too polite to correct him in front of everyone. One deadpan line,
123 characters, delivered as the router's own testimony.

Writes that single line to /output/entry.txt. Deterministic,
dependency-free, no network, no external file reads.
"""

import os

ENTRY_TEXT = "Your dad unplugged me to charge his phone, then blamed the storm, and I was too polite to correct him in front of everyone."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def validate_entry(text):
    """Check the entry fits the competition gate: 1-140 chars, not blank."""
    if not (1 <= len(text) <= 140):
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def write_entry(path, text):
    """Write the entry text to path, creating parent directories if needed."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return len(text)


def main():
    text = validate_entry(ENTRY_TEXT)
    count = write_entry(OUTPUT_PATH, text)
    print("wrote %d characters to %s" % (count, OUTPUT_PATH))


if __name__ == "__main__":
    main()
