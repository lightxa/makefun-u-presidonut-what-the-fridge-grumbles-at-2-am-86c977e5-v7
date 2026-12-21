import os

LINE = (
    "2 AM. I've kept your baking soda since 2019, the batteries you "
    "swore you'd use, and your dignity. All three went bad in the dark."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
