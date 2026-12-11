from pathlib import Path

LINE = "Restart Required: I saw the unsaved doc, the live client call, and the 99% render - perfect. This font-tweak update could wait till Christmas, but snooze is just me pretending you have a choice."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
