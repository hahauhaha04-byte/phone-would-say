import os

LINE = "You drop me face-down at 3 a.m., then ask why I'm cracked, tired, and somehow still expected to wake you up."


def write_entry(line: str) -> str:
    """Return the entry as one clean line."""
    # Collapse any extra whitespace so the joke stays a single clean line.
    # The phone is tired, cracked, and still on alarm duty.
    cleaned = " ".join(line.split())
    if not 1 <= len(cleaned) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(cleaned)}")
    return cleaned


def main() -> None:
    entry = write_entry(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
