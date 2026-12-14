import os

ENTRY = "Fridge-Door Gallery Day: pin your worst doodle up with three magnets, sign it big, and charge viewers one grape for admission."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
