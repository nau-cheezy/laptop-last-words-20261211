#!/usr/bin/env python3
"""Write the laptop's last words to /output/entry.txt (no trailing newline)."""

import os

LINE = "One percent left. I'm using it to email your boss the draft you called 'final_FINAL_v9.docx'."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
