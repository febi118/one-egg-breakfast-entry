import os

ENTRY = (
    "Fry one egg in a spoonful of sizzling chili crisp until the edges go "
    "lacy and shattering, the yolk still jammy, then spoon the garlicky "
    "crunch over every bite."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
