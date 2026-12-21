#!/usr/bin/env python3
"""Flag trailing whitespace in Markdown files.

Trailing spaces or tabs are invisible, noisy in diffs, and a leftover from
re-wrapping lines. Fenced code blocks and YAML frontmatter are skipped to
match the scope of the other checkers.

Usage:
    python3 check_whitespace.py FILE.md [FILE2.md ...]

Exits 0 when every file is clean, 1 when any violation is found.
"""

import sys


def check_file(path):
    """Return a list of line numbers with trailing whitespace."""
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
            if line != line.rstrip():
                violations.append(lineno)
    return violations


def main():
    if len(sys.argv) < 2:
        print(f"usage: {sys.argv[0]} FILE.md [FILE2.md ...]", file=sys.stderr)
        return 2
    failed = False
    for path in sys.argv[1:]:
        for lineno in check_file(path):
            failed = True
            print(f"{path}:{lineno}: trailing whitespace")
    if failed:
        return 1
    print("OK: no trailing whitespace.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
