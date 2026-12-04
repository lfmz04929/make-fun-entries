"""Hand the one-line joke to the contest grader."""

from pathlib import Path

JOKE_SOURCE = "ENTRY.txt"
GRADE_ROOT = Path("/output")
GRADE_LEAF = "entry.txt"


def collect_joke(workspace):
    # The joke stays one UTF-8 sentence with a single trailing newline.
    raw_text = (Path(workspace) / JOKE_SOURCE).read_text(encoding="utf-8")
    unix_text = raw_text.replace("\r\n", "\n").replace("\r", "\n")
    punchline = unix_text.strip("\n")
    if not punchline or "\n" in punchline:
        raise ValueError("joke entry must be one non-empty line")
    return punchline + "\n"


def stash_joke(workspace=None):
    folder = Path.cwd() if workspace is None else Path(workspace)
    joke = collect_joke(folder)
    GRADE_ROOT.mkdir(parents=True, exist_ok=True)
    written = GRADE_ROOT / GRADE_LEAF
    written.write_bytes(joke.encode("utf-8"))
    return written


if __name__ == "__main__":
    stash_joke()
