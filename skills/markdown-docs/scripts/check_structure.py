#!/usr/bin/env python3
"""Check Markdown table alignment (Rule 2) and list indent (Rule 3).

Rule 2: every table block must have all rows sharing the same pipe column
positions, one space of padding around each non-empty cell, and a `---`
separator row directly under the header.

Rule 3: continuation lines directly below a list item, with no blank line
between, must start at the column where the item's text begins.

Fenced code blocks and YAML frontmatter are skipped.

Usage:
    python3 check_structure.py FILE.md [FILE2.md ...]

Exits 0 when every file is clean, 1 when any violation is found.
"""

import re
import sys

LIST_ITEM_RE = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+\S")
SEP_CELL_RE = re.compile(r"^:?-+:?$")


def pipe_indices(line):
    """Positions of the unescaped '|' characters on a line."""
    idx = []
    for i, ch in enumerate(line):
        if ch == "|" and (i == 0 or line[i - 1] != "\\"):
            idx.append(i)
    return idx


def split_cells(line):
    """Raw text between each pair of adjacent unescaped pipes."""
    idx = pipe_indices(line)
    return [line[a + 1 : b] for a, b in zip(idx, idx[1:])]


def check_table_block(rows):
    """Validate one table block: rows is a list of (lineno, line)."""
    if len(rows) < 2:
        return []
    violations = []
    ref = pipe_indices(rows[0][1])
    for pos, (lineno, line) in enumerate(rows):
        stripped = line.strip()
        if pipe_indices(line) != ref:
            violations.append((lineno, "pipes not aligned with the header row"))
        if not stripped.startswith("|") or not stripped.endswith("|"):
            violations.append((lineno, "row must start and end with '|'"))
        cells = split_cells(line)
        if pos == 1:
            if not cells or not all(SEP_CELL_RE.match(c.strip()) for c in cells):
                violations.append((lineno, "second row must be a '---' separator"))
            continue
        for cell in cells:
            if cell.strip() and (not cell.startswith(" ") or not cell.endswith(" ")):
                violations.append((lineno, "cells need one space of padding"))
    return violations


def check_table_blocks(lines):
    """Find consecutive table rows and validate each block."""
    violations = []
    block = []
    for lineno in sorted(lines):
        line = lines[lineno]
        if line.strip().startswith("|"):
            block.append((lineno, line))
        else:
            violations.extend(check_table_block(block))
            block = []
    violations.extend(check_table_block(block))
    return violations


def check_list_indent(lines):
    """Continuation lines must indent to the list item's text column."""
    violations = []
    textcol = None
    for lineno in sorted(lines):
        line = lines[lineno]
        stripped = line.strip()
        if not stripped:
            textcol = None
            continue
        match = LIST_ITEM_RE.match(line)
        if match:
            indent, marker = match.group(1), match.group(2)
            textcol = len(indent) + len(marker) + 1
            continue
        if stripped.startswith("|"):
            continue
        if textcol is not None:
            indent = len(line) - len(line.lstrip(" "))
            if indent != textcol:
                violations.append(
                    (lineno, f"continuation indent {indent}, expected {textcol}")
                )
    return violations


def check_file(path):
    """Return a sorted list of (lineno, message) for one file."""
    violations = []
    lines = {}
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
            lines[lineno] = line
    violations.extend(check_table_blocks(lines))
    violations.extend(check_list_indent(lines))
    return sorted(violations)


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
    print("OK: tables aligned and list indents correct.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
