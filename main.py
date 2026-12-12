import os

LINE = "I blinked once, the microwave next door screamed, and all 43 of you slid off my lap."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
