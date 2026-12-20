"""Mom just learned to text: the one-liner, round two.

The old entry put her in the group chat and turned Sunday
dinner into a seating crisis. New angle: the four scariest
words in a family, arriving at 2 a.m., now defused by
retail. The dread is real, the emergency is a coupon.
"""

from pathlib import Path

# The message itself. Gate for this competition: 1-120 chars.
TEXT = (
    "Mom learned to text, so 'we need to talk' at 2 a.m. "
    "just means a coupon expires Sunday and she's already "
    "invested."
)
GATE_MAX = 120


def check_gate(text: str) -> str:
    """Refuse to send a message the gate would reject.

    One line only, too: Mom sends one text at a time, and
    the punchline cannot survive a follow-up correction.
    """
    if "\n" in text:
        raise ValueError("message must stay on one line")
    if not text.strip():
        raise ValueError("empty message")
    if len(text) > GATE_MAX:
        raise ValueError(f"{len(text)} chars, gate is {GATE_MAX}")
    return text


def destinations() -> list[Path]:
    """Judge output first, local fallback second."""
    return [Path("/output"), Path("output")]


def send() -> Path:
    message = check_gate(TEXT)
    last_error: OSError | None = None
    for folder in destinations():
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(message + "\n", encoding="utf-8")
            print(f"sent to {target} ({len(message)} chars)")
            return target
        except OSError as error:  # try the next folder
            last_error = error
    raise RuntimeError("the message had nowhere to land") from last_error


if __name__ == "__main__":
    send()
