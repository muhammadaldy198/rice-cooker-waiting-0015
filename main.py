from pathlib import Path
# One patient line, written exactly the same way every run.

LINE = "For years I've watched you scrape my crispy bottom into your bowl first, then tell guests I 'don't do that anymore.'"


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
