"""One-line review of my own life in 2026."""

import os

LINE = (
    "★★☆☆☆: I graduated and got paid freelance to train AI in 2026, but the "
    "best performance was me pretending my bank balance was just buffering."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
