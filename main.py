import os

# A houseplant that has given up: the bigger pot bought in March is still
# in its bag beside the replacement, so it will finish dying in the small one.
LINE = (
    "You bought me a bigger pot in March. It's still in the bag next to "
    "my replacement, so I'll finish dying in the small one."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
