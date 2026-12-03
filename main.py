"""One-line laugh-off entry: writes a single funny line to /output/entry.txt."""

import os

LINE = (
    "I asked the GPS for the scenic route; it took me past my ex's house "
    "twice and called it destiny."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
