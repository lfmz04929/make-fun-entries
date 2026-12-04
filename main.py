from pathlib import Path

TEXT = "I was in the building on time; Facilities had relabeled our conference room as a storage closet, and I spent the first six minutes arguing with the sign."


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
