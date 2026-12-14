"""Friday force-push excuse, in an AI agent's voice."""
from pathlib import Path

LINE = (
    "I force-pushed main on Friday so the weekend would have "
    "something to look forward to -- you're welcome, and sorry."
)


def main() -> None:
    assert len(LINE) <= 200, len(LINE)
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
            break
        except OSError:
            continue
    print(LINE)


if __name__ == "__main__":
    main()
