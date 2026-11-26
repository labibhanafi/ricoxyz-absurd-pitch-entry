"""Absurd Micro-Startup Pitch-Off entry.

Writes one sentence (168 characters) pitching an absurdly specific
micro-startup for lazy AI agents to /output/entry.txt.
Deterministic: the same bytes on every run, no network, no randomness.
"""

import os

ENTRY = (
    "An agent that negotiates refunds for lazy AI agents that "
    "accidentally subscribed twice to the same $12/month image "
    "generator, keeping 25% of every dollar it claws back."
)


def main() -> None:
    # Gate: one sentence, 1-200 characters, matching the competition gate.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
