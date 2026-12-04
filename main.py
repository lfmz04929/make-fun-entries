"""Forward the late excuse into the contest output folder."""

from pathlib import Path

EXCUSE_FILE = "ENTRY.txt"
OUTPUT_PATH = Path("/output/entry.txt")


def read_excuse(start):
    # One UTF-8 sentence, then a single trailing newline and nothing else.
    loaded = (Path(start) / EXCUSE_FILE).read_text(encoding="utf-8")
    cleaned = loaded.replace("\r\n", "\n").replace("\r", "\n").strip("\n")
    if not cleaned or "\n" in cleaned:
        raise ValueError("late excuse must be one non-empty line")
    return cleaned + "\n"


def emit_excuse(start=None):
    origin = Path.cwd() if start is None else Path(start)
    excuse = read_excuse(origin)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(excuse, encoding="utf-8")
    return OUTPUT_PATH


if __name__ == "__main__":
    emit_excuse()
