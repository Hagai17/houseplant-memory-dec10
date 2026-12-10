"""Write the houseplant note to /output/entry.txt."""
import os
ENTRY = "Thank you for telling guests I'm low-maintenance; since spring, my cracked soil has politely kept that secret for you."
def main():
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY and ENTRY.strip()
    ENTRY.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
if __name__ == "__main__":
    main()
