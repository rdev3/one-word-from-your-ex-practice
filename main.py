"""One Word From Your Ex -- make.fun entry.

Writes exactly one word, the word an ex would use to describe
the entrant, to /output/entry.txt. Deterministic: no network,
no randomness, no wall-clock, no environment secrets.
"""

import os

WORD = "Practice"


def main():
    # Gate in the kit: entry.txt must be UTF-8 text of 1 to 24
    # characters, not only white space. Fail loudly here rather
    # than submitting an invalid word.
    if not 1 <= len(WORD) <= 24 or not WORD.strip():
        raise ValueError("WORD must be 1 to 24 non-whitespace characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
