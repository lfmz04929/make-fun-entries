"""Save the one-percent excuse where the grader will read it."""

from pathlib import Path

NOTE_NAME = "ENTRY.txt"
DESTINATION = Path("/output") / "entry.txt"


def pull_note(anchor):
    # Store a single UTF-8 sentence and one trailing newline.
    note = (Path(anchor) / NOTE_NAME).read_text(encoding="utf-8")
    unified = note.replace("\r\n", "\n").replace("\r", "\n")
    trimmed = unified.strip("\n")
    if not trimmed or "\n" in trimmed:
        raise ValueError("percent excuse must be one non-empty line")
    return trimmed + "\n"


def save_note(anchor=None):
    home = Path.cwd() if anchor is None else Path(anchor)
    text = pull_note(home)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(text, encoding="utf-8", newline="\n")
    return DESTINATION


if __name__ == "__main__":
    save_note()
