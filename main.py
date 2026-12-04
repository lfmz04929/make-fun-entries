from pathlib import Path

TEXT = "Our 'quick sync' has now outlived two managers, one strategy, and the original Slack thread it was meant to close."


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
