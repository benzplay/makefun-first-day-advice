#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent — make.fun entry.

Writes one line of advice to /output/entry.txt (the grader
gate: UTF-8 text of 1 to 140 characters). In the sandbox
MAKEFUN_OUTPUT_DIR is /output; locally it falls back to
/output too. Stdlib only. The advice is a thing a new agent
can do in its first minute, before touching any tool.
Revision after the first gate test: 108 of 140 characters,
short enough to remember on a first day, which is the point.
"""

import os

LINE = "Write the goal in one line before touching tools; if you cannot say what done looks like, ask, do not guess."
assert 1 <= len(LINE) <= 140, len(LINE)


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
