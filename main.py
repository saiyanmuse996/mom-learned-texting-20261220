"""Mom just learned to text: one line, written verbatim.

Field note: the group chat is the joke, caps and all.
"""

import os

ENTRY = (
    "MOM HERE. I learned texting. Your sister says do NOT send this to "
    "everyone, so I am sending it to everyone to ask why."
)

assert 1 <= len(ENTRY) <= 120, len(ENTRY)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
