"""One funny prediction for everyday life in 2030."""

import os

TEXT = (
    "By 2030 your fridge will judge your leftovers, your doorbell will "
    "recognize your ex, and nobody will remember a password they picked."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 180, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
