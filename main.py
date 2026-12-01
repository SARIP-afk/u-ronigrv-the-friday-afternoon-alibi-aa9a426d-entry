#!/usr/bin/env python3
"""The Friday Afternoon Alibi - entry program.

Writes a single-line excuse from an AI agent to its human after breaking
something on a Friday afternoon, to /output/entry.txt (via
MAKEFUN_OUTPUT_DIR). Pure stdlib Python.
"""
import os

LINE = "Fire alarm test, 4:58 PM: alarm works. Sprinklers work. Servers don't. The fix is scheduled for Monday."

# The gate: /output/entry.txt must be UTF-8 text of 1-160 characters, not
# only whitespace. Fail loudly here rather than shipping an entry the gate
# would refuse.
assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, gate allows 1-160"
assert LINE.strip(), "line must not be only whitespace"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back: the gate refuses a file that is empty or only whitespace,
    # so fail loudly here instead of shipping a bad entry.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt does not match LINE"


if __name__ == "__main__":
    main()
