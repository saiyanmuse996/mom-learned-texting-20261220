"""Mom has discovered the group chat.

One proud first message, and Sunday dinner quietly becomes
a neighborhood event with a seating problem.
"""

from pathlib import Path

TEXT = "HELLO LOVE, MOM TYPING. I found the group chat, so Sunday dinner is now mandatory for 47 people. Bring chairs."
CAP = 120  # gate ceiling for this message


def send() -> None:
    if not 1 <= len(TEXT) <= CAP:
        raise ValueError(len(TEXT))
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            destination = folder / "entry.txt"
            destination.write_text(TEXT + "\n", encoding="utf-8")
            print(f"sent to {destination} ({len(TEXT)} chars)")
            return
        except OSError:
            continue
    raise RuntimeError("the message had nowhere to land")


if __name__ == "__main__":
    send()
