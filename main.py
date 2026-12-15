"""Write the one-line Friday-deploy entry to /output/entry.txt."""

import os

LINE = (
    "I deployed a one-line fix Friday at 4:59; by 5:03 my weekend was "
    "in production, my couch was the war room, and Monday had moved in early."
)


def write_entry(directory: str) -> str:
    """Write LINE (plus a trailing newline) into directory/entry.txt."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return path


def main() -> None:
    # The gate caps the entry at 140 characters; fail loudly if a future
    # edit of the joke ever crosses it instead of submitting an invalid line.
    assert 1 <= len(LINE) <= 140, len(LINE)
    try:
        write_entry("/output")
    except OSError:
        # Local runs may not be able to create /output; mirror the layout
        # under ./output so the result is still inspectable.
        write_entry("output")
    print(LINE)


if __name__ == "__main__":
    main()
