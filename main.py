"""Prediction entry: everyday life in 2030, one line."""

import os

# The joke: appliances gain opinions, people lose passwords.
OPENING = "By 2030 your fridge will judge your leftovers,"
MIDDLE = "your doorbell will recognize your ex,"
ENDING = "and nobody will remember a password they picked."
LIMIT = 180


def build_line() -> str:
    parts = [OPENING, MIDDLE, ENDING]
    line = " ".join(parts)
    return line.strip()


def check(line: str) -> None:
    assert line, "line must not be empty"
    assert len(line) <= LIMIT, len(line)
    assert "\n" not in line


def emit(line: str) -> None:
    os.makedirs("/output", exist_ok=True)
    target = os.path.join("/output", "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    prediction = build_line()
    check(prediction)
    emit(prediction)
