#!/usr/bin/env python3
"""make.fun entry: Funniest Late Excuse: One Sentence, Judged.

Writes one line to /output/entry.txt: one funny late excuse in a single
sentence, 199 characters or fewer.

The joke: a GPS that takes a "shortcut" straight through 2019 — not a
faster route, a different year. The driver only arrives in the present
once the traffic from the past finally catches up with them, so the
excuse is both a time-travel story and a perfectly ordinary complaint
about being stuck behind slow cars.
"""

# The excuse in one sentence: a GPS detour through 2019 that left the
# narrator waiting for the traffic to catch up with the present.
TEXT = "Sorry I'm late — my GPS took a shortcut through 2019 and I had to wait for traffic to catch up."


def main() -> None:
    import os

    assert 1 <= len(TEXT) <= 199, "entry must be 1-199 characters"
    assert TEXT.strip(), "entry must not be only whitespace"
    assert "\n" not in TEXT, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
