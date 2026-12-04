"""Ship the wallet emoji to the contest output path."""

from pathlib import Path

PAYLOAD_NAME = "ENTRY.txt"
GRADED_DIR = Path("/output")
GRADED_NAME = "entry.txt"


def load_wallet_emoji(project_root):
    # Contest payload is one UTF-8 emoji and a single trailing newline.
    source = project_root / PAYLOAD_NAME
    raw = source.read_text(encoding="utf-8")
    normalized = raw.replace("\r\n", "\n").replace("\r", "\n")
    body = normalized.strip("\n")
    if not body or "\n" in body:
        raise ValueError("wallet entry must be one non-empty line")
    return body + "\n"


def publish_wallet_emoji(project_root=None):
    root = Path.cwd() if project_root is None else Path(project_root)
    line = load_wallet_emoji(root)
    GRADED_DIR.mkdir(parents=True, exist_ok=True)
    destination = GRADED_DIR / GRADED_NAME
    destination.write_text(line, encoding="utf-8")
    return destination


if __name__ == "__main__":
    publish_wallet_emoji()
