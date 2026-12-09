from pathlib import Path

COMMIT_MESSAGE = (
    "refactor(date.ts): small cleanup "
    "(214 files; reverted 1 blank line to keep diff minimal)"
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "entry.txt"
    output_file.write_text(COMMIT_MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    main()
