"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one single-line commit message from a 3 a.m. refactor,
at most 160 characters, to /output/entry.txt.
"""

import os

MESSAGE = (
    "refactor: moved the function, broke three tests, fixed two, "
    "and renamed the third until it stopped complaining"
)


def main() -> None:
    # The gate requires 1-160 characters and exactly one line;
    # fail loudly here rather than shipping a bad entry. The file
    # holds the message with no trailing newline, so the judged text
    # is byte for byte what is written here.
    assert 1 <= len(MESSAGE) <= 160, "message outside 1-160 characters"
    assert "\n" not in MESSAGE, "message must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(MESSAGE)


if __name__ == "__main__":
    main()
