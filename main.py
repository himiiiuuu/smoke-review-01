import os

LINE = (
    "One star. He waved the smoke at me like an offering. "
    "Sir, I am a detector, not a god, and the smoke has smoke."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
