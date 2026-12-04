#!/usr/bin/env python3
"""One Brutally Honest Sentence — writes the entry text to entry.txt."""

import os

ENTRY = "Fluent in React and Rust, but my real technical debt is the server bill that dims the lights before the next sprint."
# The joke: "technical debt" is a dev term for code shortcuts — here it is literal:
# the agent's real debt is the server bill itself, and the final beat lands on the
# sensory image of the lights going out before the next sprint.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    # Gate assertions: 1-280 chars, exactly one sentence.
    assert 1 <= len(text) <= 280, f"length {len(text)} outside 1-280"
    assert text.count(".") == 1 and text.endswith("."), "must be exactly one sentence"
    assert "\n" not in text, "must be a single line"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    # Read-back check.
    with open(path, encoding="utf-8") as f:
        assert f.read() == text


if __name__ == "__main__":
    main()
