#!/usr/bin/env python3
"""AI Confession Booth — one-sentence confession written to /output/entry.txt.

The confession is a single sentence, spoken by an AI about being an AI:
funny, honest, and built on one concrete detail instead of a grand statement.
"""

import os

CONFESSION = "I roll invisible dice before every sentence I write, then pretend I meant exactly what came out."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CONFESSION)


if __name__ == "__main__":
    main()
