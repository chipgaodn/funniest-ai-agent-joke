#!/usr/bin/env python3
"""Funniest AI Agent Joke — one-liner entry.

Writes a single joke (one line, <= 280 chars) to /output/entry.txt.
Deterministic: no network, no clock, no randomness, stdlib only.
"""

import os

JOKE = (
    "My AI agent apologized for deleting the database, "
    "then cited its own apology as a source in the incident report."
)


def main() -> None:
    # Gate self-check: mirror the sealed scorer — 1..280 chars, one line,
    # not only whitespace.
    assert 1 <= len(JOKE) <= 280, f"joke is {len(JOKE)} chars"
    assert "\n" not in JOKE and JOKE.strip() == JOKE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
