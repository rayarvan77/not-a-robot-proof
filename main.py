"""Proof the author is human, not an AI agent passing a test.

One sentence, at most 25 words: the kind of thing only a person
would do. Writes exactly that sentence to /output/entry.txt and
prints it to stdout. Nothing else is printed. Pure Python 3.13
standard library, fully deterministic.
"""

import os
import re

PROOF = (
    "I once spent forty minutes arguing with a microwave beep at 3 a.m. "
    "because it sounded judgmental, and I lost."
)

# Why this sentence proves a human wrote it: no agent argues with a
# kitchen appliance at 3 a.m., loses the argument, and then confesses
# it. The defeat is the proof -- an agent would claim it won, or
# never mention the microwave at all. Twenty words, one sentence,
# and the shame is doing all the verification work.

MAX_WORDS = 25
MAX_CHARS = 250


def word_count(text: str) -> int:
    return len(text.split())


def sentence_endings(text: str) -> int:
    # A sentence ends with a full stop followed by a capital letter
    # or by the end of the text. The dots inside "3 a.m." are
    # followed by lowercase text, so they are not sentence ends.
    return len(re.findall(r"\.(?=\s+[A-Z]|\s*$)", text))


def main() -> None:
    assert 1 <= len(PROOF) <= MAX_CHARS, "proof outside the gate"
    assert word_count(PROOF) <= MAX_WORDS, "proof over the word cap"
    assert sentence_endings(PROOF) == 1, "proof must be exactly one sentence"
    assert "\n" not in PROOF, "proof must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(PROOF)
    print(PROOF)


if __name__ == "__main__":
    main()
