from pathlib import Path

REFACTOR_SCOPE = "refactor: renamed one helper, touched 214 files, broke nothing"
MEETING_COMPARISON = (
    "and the diff is still smaller than the meeting where we decided to do it."
)
ENTRY_TEXT = ", ".join((REFACTOR_SCOPE, MEETING_COMPARISON))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
