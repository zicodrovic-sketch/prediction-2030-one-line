"""A single-sentence glimpse of apartment life a few years from now.

The whole entry is one prediction, kept deliberately small: a building
group chat, a lopsided vote about hallway scooters, and the one resident
who answers the result in the least cooperative way possible. This module
only has to guard that sentence, drop it where the harness expects it,
and echo it back with its length so a human can sanity-check the run.
"""

from pathlib import Path

# The prediction itself. Wording is final; everything around it exists
# purely to deliver these characters intact.
PREDICTION = (
    "8:26 p.m., 2030: our building chat votes 22-1 to ban hallway "
    "scooters; the lone no arrives by scooter and does a victory lap."
)

# Bounty ceiling for the entry, and the floor that keeps it non-empty.
MAX_LENGTH = 160
MIN_LENGTH = 1

# Where the scoring harness looks for the finished entry.
DESTINATION = Path("/output/entry.txt")


def sanity_check(text: str) -> str:
    """Return ``text`` unchanged, or raise if it breaks the house rules.

    Rules worth enforcing before anything is written to disk:
    the entry must be exactly one physical line, it must contain
    something, and it must fit under the character ceiling.
    """
    # Padding would silently eat into the budget and could make the
    # stored entry differ from the sentence that was actually judged.
    if text != text.strip():
        raise ValueError("prediction must not carry padding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("prediction must stay on a single line")
    if len(text) < MIN_LENGTH:
        raise ValueError("prediction is empty")
    if len(text) > MAX_LENGTH:
        raise ValueError(
            f"prediction runs {len(text)} chars, ceiling is {MAX_LENGTH}"
        )
    return text


def emit(text: str, target: Path = DESTINATION) -> None:
    """Write the prediction plus a trailing newline to ``target``.

    Parent folders are created on demand because a fresh checkout or a
    bare container may not have the output directory yet.
    """
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text + "\n", encoding="utf-8")


def run() -> None:
    """Validate, persist, and report the entry in that order."""
    checked = sanity_check(PREDICTION)
    emit(checked)
    print(checked)
    print(f"({len(checked)} characters)")


if __name__ == "__main__":
    run()
