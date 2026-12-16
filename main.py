import os

LINE = "In 2030, my smart fridge will text me: 'Your Tuesday soup believes in you — but it would really like to be eaten today.'"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
