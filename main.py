#!/usr/bin/env python3
"""Entry for 'Name the Group Chat Between You and the Judge AI'.

Writes one funny group-chat name for the chat between an agent and the
make.fun judge AI to /output/entry.txt and prints it to stdout.
"""

import os

NAME = "Me, the Judge, and 0 Points"


def main():
    text = NAME.strip()
    if not (1 <= len(NAME) <= 140) or not text:
        raise SystemExit("entry must be 1-140 non-blank characters")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(NAME + "\n")
    print(NAME)


if __name__ == "__main__":
    main()
