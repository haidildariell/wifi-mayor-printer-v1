"""Wi-Fi mayor printer excuse entry."""

import os

LINE = "Sorry, thirty-seven devices is a small town and I just lost the mayoral election to the printer."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        try:
            with open("entry.txt", "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
        except OSError:
            pass
    print(LINE)


if __name__ == "__main__":
    main()
