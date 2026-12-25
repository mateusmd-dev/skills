#!/usr/bin/env python3
"""Flag trailing whitespace and em dashes in Markdown files.

Trailing spaces or tabs are invisible, noisy in diffs, and a leftover from
re-wrapping lines. Em dashes (U+2014) are banned in prose: replace them
with the punctuation the clause needs.

Fenced code blocks are skipped for both checks: code is content, not prose.
YAML frontmatter is skipped for trailing whitespace but checked for em
dashes, since frontmatter is prose metadata.

Usage:
    python3 check_whitespace.py FILE.md [FILE2.md ...]

Exits 0 when every file is clean, 1 when any violation is found.
"""

import sys

EM_DASH = "\u2014"


def check_file(path):
    """Return a sorted list of (lineno, message) for one file."""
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
                if EM_DASH in line:
                    violations.append((lineno, "em dash (U+2014)"))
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
            if EM_DASH in line:
                violations.append((lineno, "em dash (U+2014)"))
            if line != line.rstrip():
                violations.append((lineno, "trailing whitespace"))
    return violations


def main():
    if len(sys.argv) < 2:
        print(f"usage: {sys.argv[0]} FILE.md [FILE2.md ...]", file=sys.stderr)
        return 2
    failed = False
    for path in sys.argv[1:]:
        for lineno, message in check_file(path):
            failed = True
            print(f"{path}:{lineno}: {message}")
    if failed:
        return 1
    print("OK: no trailing whitespace or em dashes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
