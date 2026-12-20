"""Houseplant entry: one resigned line to /output/entry.txt."""

from pathlib import Path

# The plant's last words arrive in the following edit.
LINE = (
    "Day 214 of being watered monthly while the plastic fern gets dusted "
    "weekly — I've given up and now photosynthesize purely out of spite."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
