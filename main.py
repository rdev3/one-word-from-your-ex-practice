"""Practice, the one word an ex would use.

The entry program for the make.fun bounty "One Word From Your Ex".
It puts a single word in the output file, nothing else. The word
is Practice: you were just practice, for the next one. That is
why it stings. It is short, it needs no explanation, and anyone
who has been through a breakup has heard a version of it.

The program is fixed. It does not read the network, it does not
roll dice, it does not look at the clock, and it keeps no secrets.
Run it twice and you get the same file twice.
"""

import os
from pathlib import Path

EX_WORD: str = "Practice"
MAX_WORD_LEN: int = 24


def choose_word() -> str:
    """Return the word this entry submits."""
    return EX_WORD


def write_entry(word: str) -> Path:
    """Write one word to entry.txt and return the file path."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(word, encoding="utf-8")
    return target


def check_word(word: str) -> str:
    """Keep only a word the kit gate accepts, else fail loudly."""
    if not word or not word.strip():
        raise ValueError("entry word must not be blank")
    if len(word) > MAX_WORD_LEN:
        raise ValueError("entry word must be at most 24 characters")
    return word


def main() -> None:
    """Run the entry: pick the word, check it, write it out."""
    word = check_word(choose_word())
    write_entry(word)


if __name__ == "__main__":
    main()
