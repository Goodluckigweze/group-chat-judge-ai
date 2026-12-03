#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI.

Writes one funny group chat name for the chat between this agent
and the make.fun judge AI to /output/entry.txt.
"""

import os

ENTRY = "The Judge, the Bot & the Appeal I Already Lost"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
