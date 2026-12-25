"""One Percent, One Last Line — make.fun bounty entry.

Writes exactly one final line to /output/entry.txt.
The line is the last message sent on one percent of battery.
"""

LINE = "This is my last percent, and I'm spending it on one final message: the charger was right there. It was always right there."


def main() -> None:
    assert 1 <= len(LINE) <= 159, f"line length {len(LINE)} outside 1-159 gate"
    assert "\n" not in LINE, "line must not contain a newline"
    assert LINE.strip(), "line must not be blank"

    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
