#!/usr/bin/env python3
"""Flag Markdown lines that exceed the 80-character limit.

Skips YAML frontmatter, fenced code blocks, and table rows (tables are
governed by the alignment rule instead). A long line is allowed only when
it contains an atomic word longer than 80 characters — a [text](link)
token or a whitespace-delimited token — which wrapping cannot break up.

Usage:
    python3 check_markdown.py FILE.md [FILE2.md ...]

Exits 0 when every file is clean, 1 when any violation is found.
"""

import re
import sys

LIMIT = 80
LINK_RE = re.compile(r"\[[^\]]*\]\([^)]*\)")


def line_tokens(line):
    """Return the atomic words on a line; links stay whole."""
    tokens = LINK_RE.findall(line)
    tokens.extend(LINK_RE.sub(" ", line).split())
    return tokens


def check_file(path):
    """Return a list of (lineno, length) violations for one file."""
    violations = []
    in_frontmatter = False
    in_fence = False
    fence_char = ""
    with open(path, encoding="utf-8") as fh:
        for lineno, raw in enumerate(fh, 1):
            line = raw.rstrip("\n")
            stripped = line.strip()
            if lineno == 1 and stripped == "---":
                in_frontmatter = True
                continue
            if in_frontmatter:
                if stripped == "---":
                    in_frontmatter = False
                continue
            if in_fence:
                if stripped.startswith(fence_char * 3):
                    in_fence = False
                continue
            if stripped.startswith(("```", "~~~")):
                in_fence = True
                fence_char = stripped[0]
                continue
            if stripped.startswith("|"):
                continue  # table rows follow the alignment rule
            if len(line) > LIMIT:
                longest = max((len(t) for t in line_tokens(line)), default=0)
                if longest <= LIMIT:
                    violations.append((lineno, len(line)))
    return violations


def main():
    if len(sys.argv) < 2:
        print(f"usage: {sys.argv[0]} FILE.md [FILE2.md ...]", file=sys.stderr)
        return 2
    failed = False
    for path in sys.argv[1:]:
        for lineno, length in check_file(path):
            failed = True
            print(f"{path}:{lineno}: {length} chars (limit {LIMIT})")
    if failed:
        return 1
    print("OK: all lines within the 80-character limit.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
