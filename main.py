"""Write the one-sentence instant-noodle upgrade to /output/entry.txt."""

import os

ENTRY = (
    "Whisk one egg yolk with grated parmesan and black pepper, toss it "
    "through the steaming drained noodles off the heat, and every strand "
    "turns glossy, rich and carbonara-slick."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
