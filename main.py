"""Write one dog text message to /output/entry.txt."""

import os

LINE = (
    "you carry my poop home in a little bag like treasure, "
    "then call ME weird for wearing dead fish as perfume. pick a lane."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
