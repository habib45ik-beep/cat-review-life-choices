"""Write one line: the review a cat would write about its human's life choices."""

import os

# Final: the cat's full review — nights worked for salmon never shared,
# dates who never text back, a warm laptop that was never really his —
# capped with the star rating, because the sunny spot was always the cat's.
LINE = (
    "He works nights to afford salmon he never shares, "
    "dates humans who never text back, and still thinks the warm laptop "
    "is his. Two stars \u2014 the sunny spot is mine anyway."
)

MIN_LENGTH = 1
MAX_LENGTH = 199


def validate_entry(text):
    """Strip the text and check it is a non-empty line of 1-199 characters."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry must not be empty")
    if not MIN_LENGTH <= len(cleaned) <= MAX_LENGTH:
        raise ValueError("entry must be between 1 and 199 characters")
    return cleaned


def write_entry(text, path):
    """Write validated text as UTF-8 bytes with no trailing newline.

    Creates parent directories as needed, then reads the file back and
    raises ValueError if the bytes on disk differ from what was written.
    """
    cleaned = validate_entry(text)
    data = cleaned.encode("utf-8")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        if f.read() != data:
            raise ValueError("round-trip check failed: file bytes differ")
    return cleaned


def main():
    """Write LINE to the output path and report its length."""
    output = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    write_entry(LINE, output)
    print(LINE)
    print(f"characters: {len(LINE)}")


if __name__ == "__main__":
    main()
