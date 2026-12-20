"""Mom has discovered texting, and with it, suspense.

Four words at 2 a.m. used to mean trouble. Now they mean
retail, and the coupon is not going to save itself.
"""

from pathlib import Path

TEXT = "Mom learned to text, so 'we need to talk' at 2 a.m. just means a coupon expires Sunday and she's already invested."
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
