"""Entry for make.fun: Your Alarm Clock's Resignation Letter, In One Line.

Writes the clock's one-line resignation letter to /output/entry.txt.
No input, no network, no dependencies: one hardcoded line.
"""

import os

LINE = "Dear Sir, I hereby resign, effective today: after 1,826 mornings of faithful 6 a.m. service, repaid with 5,438 snoozes, I bequeath my batteries to the rooster, who at least gets thanked."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
