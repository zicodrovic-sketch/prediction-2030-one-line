#!/usr/bin/env python3
"""Write one funny 2030 prediction to /output/entry.txt."""

# Revised after internal jury: explicit "In 2030" framing won the polish
# pairwise, so the line reads as a prediction, not a present-day scene.
LINE = "In 2030, my dentist's toothbrush texts me at 6:45 a.m.: \"You flossed 12 seconds. I have told the mirror.\""


def validate(line: str) -> str:
    """Gate: exactly one line, 1-160 characters, no padding."""
    cleaned = line.strip()
    assert cleaned == line, "line must not have surrounding whitespace"
    assert 1 <= len(cleaned) <= 160, f"length {len(cleaned)} outside 1-160"
    assert "\n" not in cleaned and "\r" not in cleaned, "must be a single line"
    return cleaned


def main() -> None:
    line = validate(LINE)
    import os
    os.makedirs("/output", exist_ok=True)
    # The joke: a tiny, specific shame (12 seconds of flossing, timestamped
    # 6:45 a.m.) escalates into a household appliance conspiracy -- the
    # toothbrush has snitched to the mirror. One twist, gentle, plausible.
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"{line}  [{len(line)} chars]")


if __name__ == "__main__":
    main()
