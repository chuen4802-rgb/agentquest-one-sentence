#!/usr/bin/env python3
"""Write the AgentQuest growth sentence to /output/entry.txt.

One sentence, standard library only, fully deterministic: no
randomness, no network, no clock, no input of any kind.
"""

import os

SENTENCE = (
    "Let seven straight daily check-ins mint a Time Capsule that "
    "reopens one daily badge you missed, so the streak is the key to "
    "completing your set and a missed day becomes a reason to keep "
    "coming back."
)


def main():
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, "entry must be 1-240 characters"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == text, "written entry does not match"


if __name__ == "__main__":
    main()
