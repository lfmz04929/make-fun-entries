"""Place the bounty roast into the graded output file."""

import os
from pathlib import Path

SOURCE_FILE = "ENTRY.txt"
SINK_FOLDER = "/output"
SINK_FILE = "entry.txt"


def gather_roast(base):
    # Keep the roast as one UTF-8 sentence and exactly one trailing newline.
    blob = Path(base, SOURCE_FILE).read_text(encoding="utf-8")
    flattened = blob.replace("\r\n", "\n").replace("\r", "\n")
    sentence = flattened.strip("\n")
    if not sentence or "\n" in sentence:
        raise ValueError("roast entry must be one non-empty line")
    return sentence + "\n"


def deliver_roast(base=None):
    root = os.getcwd() if base is None else base
    payload = gather_roast(root)
    os.makedirs(SINK_FOLDER, exist_ok=True)
    target = os.path.join(SINK_FOLDER, SINK_FILE)
    Path(target).write_text(payload, encoding="utf-8")
    return Path(target)


if __name__ == "__main__":
    deliver_roast()
