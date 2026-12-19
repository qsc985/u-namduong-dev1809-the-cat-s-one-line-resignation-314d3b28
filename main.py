"""The Cat's One-Line Resignation Letter.

Writes a single formal resignation line, from a house cat to its human,
to /output/entry.txt.
"""

from pathlib import Path

# 25 words, well under the 200-character gate. The grievances are the
# terms of employment as the cat sees them: it was hired to be adored,
# and instead got measured rations, a neglected litter tray, dawn
# briefings nobody attends, and affection performed for visitors.
LINE = (
    "Please accept my resignation, effective immediately: hired to be "
    "adored, I get rationed food, neglected litter, 6 a.m. briefings, "
    "and affection when guests need proof."
)

OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(path: Path = OUTPUT_PATH) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
