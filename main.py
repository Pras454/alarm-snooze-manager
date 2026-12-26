"""Your Alarm Clock Writes Your Excuse Note."""

import os

LINE = (
    "To whom it may concern: I did ring, loudly and repeatedly, but "
    "he called me a liar in his sleep and promoted the snooze "
    "button to manager."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert LINE.strip() == LINE and "\n" not in LINE
    assert LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
