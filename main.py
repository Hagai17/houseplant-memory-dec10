import os

ENTRY = "Thank you for telling guests I'm low-maintenance; my cracked soil has politely kept that secret since spring."

def main():
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.strip() == ENTRY and ENTRY
    assert "\n" not in ENTRY and "\r" not in ENTRY
    ENTRY.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

if __name__ == "__main__":
    main()
