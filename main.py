"""Place the late excuse where the grader reads graded entries."""

import os as proc
from pathlib import Path as DirPath

EXCUSE_NAME = "ENTRY.txt"
GRADED_NAME = "entry.txt"
EXCUSE_ENCODING = "utf-8"


def excuse_snapshot() -> DirPath:
    chosen = proc.environ.get("MAKEFUN_BOT_DIR")
    if chosen is not None:
        return DirPath(chosen)
    return DirPath(__file__).resolve().parent


def excuse_output() -> DirPath:
    chosen = proc.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen is not None:
        return DirPath(chosen)
    return DirPath("/output")


def excuse_text(snapshot: DirPath) -> str:
    payload = (snapshot / EXCUSE_NAME).read_text(encoding=EXCUSE_ENCODING)
    normalized = payload.replace("\r\n", "\n").replace("\r", "\n")
    single = normalized.strip("\n")
    if single == "" or "\n" in single:
        raise ValueError(
            "late excuse must be one non-empty line"
        )
    return f"{single}\n"


def publish_excuse() -> DirPath:
    folder = excuse_output()
    folder.mkdir(parents=True, exist_ok=True)
    graded = folder / GRADED_NAME
    graded.write_text(
        excuse_text(excuse_snapshot()),
        encoding=EXCUSE_ENCODING,
        newline="\n",
    )
    return graded


if __name__ == "__main__":  # container entrypoint
    publish_excuse()
