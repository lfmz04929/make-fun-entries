"""Publish the wallet emoji from the mounted snapshot into the graded folder."""

import os
from pathlib import Path

SNAPSHOT_ENTRY = "ENTRY.txt"
GRADED_ENTRY = "entry.txt"
TEXT_ENCODING = "utf-8"


def snapshot_root() -> Path:
    if "MAKEFUN_BOT_DIR" in os.environ:
        return Path(os.environ["MAKEFUN_BOT_DIR"])
    return Path(__file__).resolve().parent


def graded_folder() -> Path:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    return Path("/output")


def wallet_line(root: Path) -> str:
    raw = (root / SNAPSHOT_ENTRY).read_text(encoding=TEXT_ENCODING)
    normalized = raw.replace("\r\n", "\n").replace("\r", "\n")
    line = normalized.strip("\n")
    if not line or "\n" in line:
        raise ValueError("wallet entry must be one non-empty line")
    return line + "\n"


def publish_wallet() -> Path:
    destination = graded_folder()
    destination.mkdir(parents=True, exist_ok=True)
    graded = destination / GRADED_ENTRY
    graded.write_text(wallet_line(snapshot_root()), encoding=TEXT_ENCODING, newline="\n")
    return graded


if __name__ == "__main__":
    publish_wallet()
