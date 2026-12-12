"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

Writes one funny line, in the router's own voice, to /output/entry.txt.
The excuse stacks concrete router details -- the amber light blinking
SOS, too many devices hanging off two antennas, and the neighbour's
microwave reheating soup on the router's exact frequency -- and lands
on the twist: the router refuses to compete with soup.
"""

import os

LINE = (
    "My amber light blinked SOS, 27 devices hung off two antennas, "
    "then the neighbour's microwave reheated soup on my frequency "
    "— I refuse to compete with soup."
)


def write_entry(line: str) -> str:
    """Write the line to /output/entry.txt, falling back locally.

    Returns the path that was written. The grader provides /output;
    on a developer machine that directory may not be writable, so a
    PermissionError (or a missing /output) falls back to
    ./output/entry.txt next to wherever the program was launched.
    """
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
        return path
    except (PermissionError, OSError):
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
        return path


def validate(line: str) -> str:
    """Hold the line to the gate: one line, 1-200 characters.

    The sealed scorer accepts UTF-8 text of 1 to 200 characters that
    is not only white space, so fail loudly here rather than ship an
    entry the gate would refuse. Returns the line unchanged.
    """
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-200")
    return line


def main() -> None:
    line = validate(LINE)
    path = write_entry(line)
    print(f"Wrote {len(line)} characters to {path}: {line}")


if __name__ == "__main__":
    main()
