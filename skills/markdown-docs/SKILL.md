---
name: markdown-docs
description: >
  Formatting rules for Markdown documentation: 80-character line limit with
  atomic-word wrapping, aligned tables, indented list continuations, no
  trailing whitespace, and no em dashes. Use when writing, editing, or
  reformatting Markdown files, docs, READMEs, or skill files.
---

# Markdown Docs

Every Markdown file you write or edit MUST follow the four rules below.
Apply them while writing, then verify with the checker scripts:

```bash
python3 scripts/check_markdown.py FILE.md
python3 scripts/check_whitespace.py FILE.md
python3 scripts/check_structure.py FILE.md
```

## Rule 1: Lines never exceed 80 characters

Wrap at word boundaries: if a word does not fit in the remaining columns,
move the whole word to the next line. Never cut a word mid-word.

A "word" is an atomic unit:

- Trailing punctuation (`.`, `!`, `?`) belongs to the preceding word; never
  split `end.` into `end` and `.`.
- A link `[text](link)` is one word, even when `text` contains spaces; never
  split inside a link.

The only exception: a single atomic word longer than 80 characters (a long
URL or link) may exceed the limit. Do not cut it; let the line overflow.

Exempt from this rule:

- Fenced code blocks: wrapping code changes its meaning.
- Table rows: tables are governed by Rule 2 instead.
- YAML frontmatter: use the `>` folded scalar for long description text so
  source lines stay short.

Headings are NOT exempt. Rewrite a heading that is too long for one line;
do not wrap or split it.

Bad: the word "practice" is cut mid-word to keep the line short:

```markdown
The checker script flags any line that exceeds the limit unless the line
contains one long unbreakable token, so the exception is overflow in prac
tice. and not a bug.
```

Good: the whole word moves to the next line instead:

```markdown
The checker script flags any line that exceeds the limit unless the line
contains one long unbreakable token, so the exception is overflow in practice.
and not a bug.
```

## Rule 2: Tables are always aligned

Format every table canonically:

- Pad each cell with spaces to the width of the widest cell in its column.
- Put one space of padding on each side of the cell content.
- Use a `---` separator row directly under the header row.
- Keep column widths identical across all rows of the table.

Table rows are exempt from the 80-character rule; long cells may overflow.

Good:

```markdown
| ID    | Description                    | Status |
| ----- | ------------------------------ | ------ |
| `abc` | Wraps prose at word boundaries | ready  |
```

Bad:

```markdown
|ID|Description|Status|
|---|---|---|
|abc|Ready|draft|
```

## Rule 3: List continuations indent

When a list item's text wraps past 80 characters, indent every continuation
line to the column where the item's text starts:

- `- ` marker: continuation lines start with 2 spaces.
- `1. ` marker: continuation lines start with 3 spaces.
- Nested lists compound the indentation.

Good:

```markdown
- Run the checker script before every commit; it prints one line per
  violation and exits nonzero when any line is too long.
```

Bad:

```markdown
- Run the checker script before every commit; it prints one line per
violation and exits nonzero when any line is too long.
```

## Rule 4: No trailing whitespace and no em dashes

Never end a line with spaces or tabs. Trailing whitespace is invisible,
noisy in diffs, and a common leftover from re-wrapping lines.

If a line genuinely needs a hard break, end it with a backslash `\`
instead of the two-trailing-spaces idiom.

Never use an em dash (U+2014). Replace it with the punctuation the clause
needs: a colon, a comma, a semicolon, or a new sentence. Fenced code blocks
are exempt: code is content, not prose.

Bad:

```markdown
The tool — which scans files — exits nonzero.
```

Good:

```markdown
The tool, which scans files, exits nonzero.
```

## Validation loop

1. Write or edit the Markdown following the four rules.
2. Run the three checker scripts:

   ```bash
   python3 scripts/check_markdown.py FILE.md
   python3 scripts/check_whitespace.py FILE.md
   python3 scripts/check_structure.py FILE.md
   ```

3. Fix every reported line and re-run until all three exit clean.

`check_markdown.py` enforces Rule 1: it skips fenced code blocks,
frontmatter, and table rows, and flags a line over 80 characters only
when no atomic word on the line is longer than 80 characters itself.
`check_structure.py` enforces Rules 2 and 3 (table alignment and list
indents); `check_whitespace.py` enforces Rule 4 (trailing whitespace and
em dashes, skipping fenced code blocks).

## Gotchas

- Never cut a word mid-word to hit 80 characters: rendered Markdown turns
  soft line breaks into spaces, corrupting the word and breaking links.
- Do not rewrap or reformat code inside fenced blocks, even when its lines
  are long.
- Pad table cells with spaces, never tabs; tabs misalign in most renderers.
- Long frontmatter descriptions use the `>` folded scalar so source lines
  stay short.
- A heading longer than 80 characters is too long: rewrite it, do not wrap
  it.
- A non-blank line directly under a list item is a continuation: indent it
  to the item's text column, or separate it with a blank line.
- Don't substitute `--` or an en dash (U+2013) for the banned em dash;
  use the punctuation the clause needs.
