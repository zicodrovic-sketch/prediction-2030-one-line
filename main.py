#!/usr/bin/env python3
"""Write one funny 2030 prediction to /output/entry.txt."""

# Re-entry revision: the toothbrush incumbent sank in round two, so the
# internal jury picked a fresh building-chat scene over appliance jokes.
# A near-unanimous vote, one exact timestamp, and the dissenter arriving
# on the very thing being banned gives one visual, wholesome twist.
LINE = "8:26 p.m., 2030: our building chat votes 22-1 to ban hallway scooters; the lone no arrives by scooter and does a victory lap."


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
    # The joke: democracy at building scale. Twenty-two neighbours ban
    # hallway scooters at 8:26 p.m., and the single dissenting vote rolls
    # in on a scooter and celebrates with a victory lap -- plausible group
    # chat behaviour, one contradiction, no victim.
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"{line}  [{len(line)} chars]")


if __name__ == "__main__":
    main()
