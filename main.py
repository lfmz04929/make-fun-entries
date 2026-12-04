"""Copy the laugh-off line out of the snapshot for grading."""

import os as host
from pathlib import Path as FsPath

NOTE_NAME = "ENTRY.txt"
RESULT_NAME = "entry.txt"
JOKE_ENCODING = "utf-8"


def locate_snapshot() -> FsPath:
    override = host.environ.get("MAKEFUN_BOT_DIR")
    if override is not None:
        return FsPath(override)
    here = FsPath(__file__).resolve()
    return here.parent


def locate_output() -> FsPath:
    override = host.environ.get("MAKEFUN_OUTPUT_DIR")
    if override is not None:
        return FsPath(override)
    return FsPath("/output")


def validated_joke(snapshot: FsPath) -> str:
    contents = (snapshot / NOTE_NAME).read_text(encoding=JOKE_ENCODING)
    unified = contents.replace("\r\n", "\n").replace("\r", "\n")
    only_line = unified.strip("\n")
    if only_line == "" or ("\n" in only_line):
        raise ValueError(
            "joke entry must be one non-empty line"
        )
    return f"{only_line}\n"


def write_graded_joke() -> FsPath:
    sink = locate_output()
    sink.mkdir(parents=True, exist_ok=True)
    graded = sink / RESULT_NAME
    graded.write_text(
        validated_joke(locate_snapshot()),
        encoding=JOKE_ENCODING,
        newline="\n",
    )
    return graded


if __name__ == "__main__":  # production entrypoint
    write_graded_joke()
