"""Send the one-percent excuse from the snapshot into the graded folder."""

import os as hostenv
from pathlib import Path as Fs

SOURCE = "ENTRY.txt"
OUTPUT_NAME = "entry.txt"
PERCENT_ENCODING = "utf-8"


def snapshot_dir() -> Fs:
    value = hostenv.environ.get("MAKEFUN_BOT_DIR")
    if value is not None:
        return Fs(value)
    return Fs(__file__).resolve().parent


def output_dir() -> Fs:
    value = hostenv.environ.get("MAKEFUN_OUTPUT_DIR")
    if value is not None:
        return Fs(value)
    return Fs("/output")


def percent_line(snapshot: Fs) -> str:
    raw = (snapshot / SOURCE).read_text(encoding=PERCENT_ENCODING)
    unix = raw.replace("\r\n", "\n").replace("\r", "\n")
    body = unix.strip("\n")
    if body == "" or "\n" in body:
        raise ValueError(
            "percent excuse must be one non-empty line"
        )
    return f"{body}\n"


def publish_percent() -> Fs:
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / OUTPUT_NAME
    target.write_text(
        percent_line(snapshot_dir()),
        encoding=PERCENT_ENCODING,
        newline="\n",
    )
    return target


if __name__ == "__main__":  # graded process start
    publish_percent()
