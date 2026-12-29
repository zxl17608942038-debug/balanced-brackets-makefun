"""Balanced brackets checker.

Reads every ``.in`` file in MAKEFUN_INPUT_DIR (or /input) and writes the
matching ``.out`` file in MAKEFUN_OUTPUT_DIR (or /output).

Rules, per line (lines split on LF bytes only; a trailing LF does not add
a line; an empty file produces an empty output):

- Only the six bracket bytes ``()[]{}`` count. Every other byte -- letters,
  spaces, CR, NUL, a UTF-8 BOM, multi-byte Unicode -- is ignored.
- Brackets must nest in stack order: ``([{}])`` is balanced, ``([)]`` is not.
- An empty line (no brackets) is balanced.
- Output is one ``true``/``false`` line per input line, LF-terminated.

The scan works on raw bytes with a compiled regex, so it never decodes
text and cannot choke on invalid UTF-8, and the stack holds plain ints
(the expected closing byte), which keeps deep nesting cheap.
"""

import os
import re

_BRACKETS = re.compile(rb"[()\[\]{}]")
# Opening byte -> the closing byte it expects.
_EXPECTED = {40: 41, 91: 93, 123: 125}  # ( -> )   [ -> ]   { -> }


def is_balanced(line: bytes) -> bool:
    """True when the brackets in one line nest correctly."""
    stack: list[int] = []
    push = stack.append
    pop = stack.pop
    for token in _BRACKETS.findall(line):
        byte = token[0]
        expected = _EXPECTED.get(byte)
        if expected is not None:
            push(expected)
        elif not stack or pop() != byte:
            return False
    return not stack


def solve(data: bytes) -> bytes:
    """Map raw input bytes to raw output bytes, line by line."""
    if not data:
        return b""
    lines = data.split(b"\n")
    if lines[-1] == b"":
        # A trailing LF ends the last line; it does not start a new one.
        lines.pop()
    out = [b"true" if is_balanced(line) else b"false" for line in lines]
    return b"\n".join(out) + b"\n"


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    for name in sorted(os.listdir(in_dir)):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(in_dir, name), "rb") as f:
            data = f.read()
        out_name = name[:-3] + ".out"
        with open(os.path.join(out_dir, out_name), "wb") as f:
            f.write(solve(data))


if __name__ == "__main__":
    main()
