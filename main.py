"""One line spoken by the Christmas tree on Christmas morning.

The tree has held a crooked star since December 1st on a dry water
bowl, and it finally gets one sentence before the presents are torn.
"""

import os

LINE = (
    "I've held this crooked star since December 1st, my water bowl's "
    "been dry since Tuesday, and the cat just moved in rent-free."
)


def main():
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        pass
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
