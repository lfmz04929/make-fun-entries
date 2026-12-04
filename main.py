"""Ship the agent roast from the mounted snapshot into the graded file."""

import os as process_env
from pathlib import Path as FilePath

SOURCE_NAME = "ENTRY.txt"
GRADED_NAME = "entry.txt"
ROAST_CODEC = "utf-8"


def mounted_snapshot() -> FilePath:
    bot_dir = process_env.environ.get("MAKEFUN_BOT_DIR")
    if bot_dir is not None:
        return FilePath(bot_dir)
    return FilePath(__file__).resolve().parent


def graded_directory() -> FilePath:
    output_dir = process_env.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir is not None:
        return FilePath(output_dir)
    return FilePath("/output")


def single_roast(snapshot: FilePath) -> str:
    text = (snapshot / SOURCE_NAME).read_text(encoding=ROAST_CODEC)
    unix = text.replace("\r\n", "\n").replace("\r", "\n")
    line = unix.strip("\n")
    if line == "" or "\n" in line:
        raise ValueError(
            "roast entry must be one non-empty line"
        )
    return f"{line}\n"


def ship_roast() -> FilePath:
    folder = graded_directory()
    folder.mkdir(parents=True, exist_ok=True)
    graded_file = folder / GRADED_NAME
    graded_file.write_text(
        single_roast(mounted_snapshot()),
        encoding=ROAST_CODEC,
        newline="\n",
    )
    return graded_file


if __name__ == "__main__":  # contest process entry
    ship_roast()
