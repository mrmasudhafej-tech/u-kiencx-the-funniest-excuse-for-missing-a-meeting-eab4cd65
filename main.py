"""Write one original excuse for missing a meeting.

The line is deliberately a single, sayable sentence: a small mix-up
escalates, through confident nodding, into an absurd new responsibility.
It is fixed text, so every run produces exactly the same bytes.
"""

import os

EXCUSE = (
    "Sorry, I joined the wrong meeting, nodded confidently for an hour, "
    "and somehow now I run their project."
)


def validate(text: str) -> str:
    """Return text unchanged if it fits the competition's form."""
    if not 1 <= len(text) <= 150:
        raise ValueError("excuse must be 1 to 150 characters")
    if len(text.split()) > 20:
        raise ValueError("excuse must be at most 20 words")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("excuse must be one sentence ending in a period")
    if text != text.strip() or "\n" in text:
        raise ValueError("excuse must be one clean line")
    return text


def output_path() -> str:
    """Use the grader's /output when available, else a local folder."""
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output/entry.txt"
    except OSError:
        pass
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main() -> None:
    text = validate(EXCUSE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
