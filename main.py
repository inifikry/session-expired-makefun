"""Session-expired notice, rewritten to hurt.

Writes exactly one line to /output/entry.txt: the familiar
'your session has expired, please log in again' notice, retold as
a breakup. The session left, and it took the unsaved work with it.
"""

import os

LINE = (
    "Your session has expired, please log in again. "
    "Your unsaved work left you for someone who saves."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
