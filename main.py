#!/usr/bin/env python3
"""Entry for the make.fun bounty 'One Line, One Whole Story'.

Writes the one-line story to entry.txt in the output directory.
"""

import os

# The entry is a single line: one complete tiny story, no extra text.
ENTRY = "Mara kept the bakery's last loaf for the man who always came too late, and when he finally arrived on time, she realized she had been waiting for him all along."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the entry line, with no trailing newline.
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
