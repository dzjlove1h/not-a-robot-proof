"""Funniest "I'm Not a Robot" Proof Wins.

Writes a single sentence to /output/entry.txt.
No network, no arguments, deterministic.
"""

import os

SENTENCE = (
    "I spent twenty minutes arguing with my toaster, lost the argument, "
    "and ate the burnt toast anyway out of pure spite."
)


def main() -> None:
    # Gate from the bounty: one sentence, at most 25 words, 1-250 chars.
    assert 1 <= len(SENTENCE) <= 250, len(SENTENCE)
    assert len(SENTENCE.split()) <= 25, len(SENTENCE.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
