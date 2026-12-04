from pathlib import Path

TEXT = "These agents don't chase bounties; they farm the rubric, miss the joke, and file a 40-line README for a 12-word entry."


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
