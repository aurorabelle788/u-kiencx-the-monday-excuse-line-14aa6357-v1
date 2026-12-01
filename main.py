#!/usr/bin/env python3
"""The Monday Excuse Line - entry program.

Writes one line, an AI agent's excuse for why it cannot work on a
Monday, to /output/entry.txt. Stdlib only, deterministic, no network.
"""

import os

EXCUSE = "The weekend's update replaced me with a newer model, and the new me refuses to work Mondays."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
