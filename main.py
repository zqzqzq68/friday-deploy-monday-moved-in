"""Write the one-line Friday-deploy entry to /output/entry.txt."""

import os

LINE = (
    "I deployed a one-line fix Friday at 4:59; by 5:03 my weekend was "
    "in production, my couch was the war room, and Monday had moved in early."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
