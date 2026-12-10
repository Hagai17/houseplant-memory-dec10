"""Write the houseplant's one-line note to /output/entry.txt."""

import os

# Final note: polite on the surface, cutting underneath. One concrete
# detail (cracked soil), a long memory (since spring), and the plant's
# own weary voice doing the owner one last favour.
ENTRY = (
    "Thank you for telling guests I'm low-maintenance; "
    "since spring, my cracked soil has politely kept that secret for you."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
