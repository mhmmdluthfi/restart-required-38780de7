from pathlib import Path

LINE = "Restart Required: You're mid-sentence, screen-sharing with the client, doc unsaved. Perfect — that's my cue. I've been ready since Tuesday. 'Remind me later' means 10 minutes. There is no later."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
