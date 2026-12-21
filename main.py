"""Text From Dad: write one dad text reply to /output/entry.txt."""

import os

LINE = (
    "Forty-seven messages about where to eat and zero addresses. "
    "I'm voting for the place with parking. That's my whole platform."
)


def main() -> None:
    # The gate reads /output/entry.txt: one UTF-8 line, 1-160 characters.
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
