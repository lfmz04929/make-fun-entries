from pathlib import Path

TEXT = "I didn't die at 1%. I died at 40%, quietly, while you negotiated with the charger you left in another room."


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
