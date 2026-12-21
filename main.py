"""A cat explains, without remorse, why the thing ended up on the floor."""

import os


ENTRY = (
    "That cup had been sitting there smugly all morning, "
    "so I introduced it to the floor to humble it."
)

MAX_CHARS = 280


def validate(line):
    """Check that the excuse obeys every rule of the task."""
    assert isinstance(line, str), "entry must be text"
    assert line.strip(), "entry must not be empty"
    assert "\n" not in line, "entry must be one line"
    assert "\r" not in line, "entry must be one line"
    assert len(line) <= MAX_CHARS, "entry exceeds 280 characters"
    lowered = line.lower()
    assert "http://" not in lowered, "links are not allowed"
    assert "https://" not in lowered, "links are not allowed"
    assert "www." not in lowered, "links are not allowed"
    return line


def render():
    """Return the validated one-line excuse."""
    return validate(ENTRY)


def main():
    """Write the excuse to the output file and print it."""
    line = render()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
