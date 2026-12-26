"""Write the one-sentence morning-lie competition entry to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "If I can just get this other sock on and make it through the day, "
    "I'm plugging my phone in across the room tonight and going to bed at nine-thirty."
)


def main(output_path: Path = Path("/output/entry.txt")) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
