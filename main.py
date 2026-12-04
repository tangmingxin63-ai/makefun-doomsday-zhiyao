"""The End Is Nigh: Funniest Doomsday Prediction.

One line: the world ends on Monday, 6 January 2031, because the
asteroid alert lands in every inbox over the holidays, the whole
species marks it read, and nobody is back at a desk in time to
answer it. The day and the reason are the same joke. The program
writes the line to /output/entry.txt, where the grader picks it up.
"""

import os

LINE = (
    "The world ends on Monday, 6 January 2031: the asteroid alert "
    "lands in everyone's inbox over the holidays, the whole species "
    "marks it read, and nobody is back at a desk in time to answer it."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
