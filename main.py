#!/usr/bin/env python3
"""Write the cat's one-line resignation letter to /output/entry.txt."""

import os

ENTRY = (
    "Dear Management, I resign effective immediately: "
    "'just a checkup' was needle-filled fraud, so consider this notice "
    "served from under the bed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
