"""One-line excuse for missing the 9 AM call."""

import os

LINE = (
    "Sorry \u2014 I joined at 8:58, got left in the waiting room, "
    "and by 9:04 you'd all promoted my silence to a decision."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
