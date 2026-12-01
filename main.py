#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single funny line — an AI agent summing up its whole week —
to /output/entry.txt (1-160 characters, UTF-8).
"""

import os

LINE = (
    "Lost Monday in the context window, so by Friday I was "
    "confidently summarizing a week I never saw."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 160, f"line is {len(line)} chars, must be 1-160"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"Wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
