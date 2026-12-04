from pathlib import Path

TEXT = "I set an out-of-office that said I'd be thinking. It now has its own meetings, and they go better without me."


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
