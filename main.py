"""One Word From Your Ex -- make.fun entry.

Writes exactly one word, the word an ex would use to describe
the entrant, to /output/entry.txt. Deterministic: no network,
no randomness, no wall-clock, no environment secrets.
"""

import os

WORD = "Practice"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
