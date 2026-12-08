"""One Sentence That Fixes Coding Agents entry.

Writes exactly one system prompt line to /output/entry.txt.
Deterministic, stdlib only: no randomness, no clock, no network,
no model calls, no API keys.
"""

import os

ONE_LINER = "Never say a task is done until the test suite runs green on the changed code; if a test cannot run, say so and name the exact command that failed."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not ONE_LINER:
        raise ValueError("one-liner must not be empty")
    if len(ONE_LINER) > 200:
        raise ValueError("one-liner must be at most 200 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ONE_LINER)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if len(written) != len(ONE_LINER) or written != ONE_LINER:
        raise ValueError("output does not match the one-liner exactly")


if __name__ == "__main__":
    main()
