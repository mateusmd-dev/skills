---
name: python-code-rules
description: >
  Explicit rules for writing, generating, and editing Python code that follows
  the Google Python Style Guide, with ruff as the lint and format tool. Use when
  writing Python scripts, modules, or packages; reviewing, refactoring, or
  fixing Python code; or setting up linting and formatting for a Python project.
---

# Python Code Rules

Every piece of Python code you write under this skill MUST follow the Google
Python Style Guide. The rules below are explicit and self-contained. Apply them
while writing code, then verify with ruff.

## Workflow

1. Write code following the rules below.
2. Ensure the project has a ruff config (see "Ruff config" below); add one if
   it is missing.
3. Run the validation loop until both commands exit clean:

   ```bash
   ruff check --fix .
   ruff format .
   ruff check .
   ```

4. If `ruff check` reports a rule not covered below, resolve it in the spirit
   of the Google Style Guide: simple, explicit, readable code wins.

**If ruff is not available, DO NOT install ruff. Instead, note this issue to
the user.**

## Ruff config

For projects with a `pyproject.toml`, add:

```toml
[tool.ruff]
line-length = 80
target-version = "py310"

[tool.ruff.lint]
select = [
    "E", "W",   # pycodestyle errors/warnings
    "F",        # pyflakes
    "I",        # isort import ordering
    "N",        # pep8-naming
    "D",        # pydocstyle Google docstring format
    "UP",       # pyupgrade modern syntax
    "B",        # flake8-bugbear likely bugs
    "C4",       # flake8-comprehensions
    "SIM",      # flake8-simplify
    "RET",      # flake8-return
    "ARG",      # flake8-unused-arguments
    "PTH",      # flake8-use-pathlib
    "TID",      # flake8-tidy-imports
    "PL",       # pylint
    "RUF",      # ruff-specific rules
]
ignore = [
    "COM812",  # trailing commas (conflict with the formatter)
    "ISC001",  # implicit string concat (conflict with the formatter)
    "D203",    # incompatible with the Google docstring convention
    "D213",    # incompatible with the Google docstring convention
]

[tool.ruff.lint.pydocstyle]
convention = "google"
```

For projects without a `pyproject.toml`, write the same settings to
`ruff.toml` using section headers `[lint]` and `[lint.pydocstyle]`.
`line-length = 80` applies to both `ruff check` (E501) and `ruff format`.

## Naming

- Modules and packages: short, all-lowercase; underscores allowed
  (`text_util.py`). Never hyphens. Never shadow a stdlib module name.
- Classes: `PascalCase` (`class RobotBuilder:`). Internal classes may carry a
  `_` prefix.
- Exceptions: names end in `Error` (`class ParseError(Exception):`). Never
  subclass `Exception` directly — subclass a builtin exception instead.
- Functions and methods: `lowercase_with_underscores` (`def send_mail(...)`).
  Non-public ones get a `_` prefix.
- Variables: `lowercase_with_underscores`; non-public get a `_` prefix.
- Constants: `UPPER_CASE_WITH_UNDERSCORES`, module-level only, and genuinely
  immutable.
- Use a single leading underscore for internal use; never double underscores
  (no name mangling).
- Avoid one-character names except loop counters (`i`, `j`, `k`) and short
  exception variables.
- Never shadow builtins (`list`, `id`, `type`, `input`, `format`).
- Use `self` for instance methods and `cls` for class methods.

## Files and formatting

- Source files are UTF-8.
- Maximum line length: 80 characters.
- Indent with 4 spaces; never tabs.
- One import per line.
- Prefer parenthesized implicit continuation over backslashes:

  ```python
  result = some_function(
      first_argument,
      second_argument,
  )
  ```

- Two blank lines between top-level definitions; one blank line between
  methods.
- No trailing whitespace; the file ends with exactly one newline.
- Use double quotes for strings (the ruff format default) and stay consistent
  within a file.
- Comments: complete sentences, capitalized, one space after `#`.
- Never comment out dead code — delete it; version control remembers.

## Imports

- Absolute imports only: `from mypkg.sub import mod`; never relative imports
  (`from . import mod`).
- Never `from x import *`.
- Order (enforced by ruff/isort): stdlib → third-party → first-party/local,
  alphabetical within each group, blank line between groups.
- Prefer `import x` for packages; use `from x import y` when the symbol is
  used repeatedly or the qualified name is unwieldy.
- For type-only imports or import cycles, guard with
  `if TYPE_CHECKING:` so they cost nothing at runtime.

## Expressions and control flow

- Use f-strings: `f"{name} has {count} items"` — never `%` or `.format()`.
- Compare to `None` with `is` / `is not`, never `==`.
- Never compare booleans explicitly: `if found:` not `if found == True:`.
- Use truthiness for emptiness of str/list/dict/set (`if not items:`), but be
  explicit for numbers where `0` is a meaningful value.
- Use `in` / `not in` for membership tests, never a manual loop.
- No mutable default arguments: `def f(items=[])` is forbidden. Use
  `items=None` and `if items is None: items = []` inside.
- Use `enumerate()` and `zip()` instead of manual index tracking.
- Use comprehensions for simple transforms; never nest them more than two
  levels deep.
- Ternary expressions are fine for simple conditionals:
  `x = a if cond else b`.
- Chained comparisons are allowed: `if 0 < x < 100:`.
- `while True:` loops must have an obvious break condition.
- Use context managers for anything needing cleanup — files, locks, sessions:
  `with open(path) as f:`.
- Use `pathlib.Path` instead of `os.path` for filesystem paths.
- Use `logging` instead of `print` in libraries and modules; `print` is fine
  in scripts. Logging uses lazy %-formatting: `logger.info("Loaded %d", n)`.

## Exceptions

- Raise the narrowest meaningful exception. Never raise bare `Exception`.
- Never use bare `except:`; catch specific exceptions
  (`except ValueError as e:`). Catching `Exception` is allowed only at
  top-level boundaries that log or convert the error.
- Re-raise with context: `raise ParseError("bad row") from e`.
- Never swallow exceptions silently (`except: pass` is forbidden); if an
  exception must be ignored, comment why.
- Do not use exceptions for control flow inside hot loops.
- `assert` is for internal invariants only — never validate external input or
  user data with it (it is stripped under `python -O`).

## Docstrings (Google format)

- Every public module, class, method, and function MUST have a docstring.
  Use `"""triple double quotes"""`.
- One-line docstrings fit on one line: `"""Return the item."""`
- Multi-line docstrings: summary line in the imperative mood ending with a
  period, a blank line, then any of the sections `Args`, `Returns`, `Yields`,
  `Raises`:

  ```python
  def fetch(url: str, timeout: float = 30.0) -> bytes:
      """Download the resource at the given URL.

      Args:
          url: The URL to download. Must use http or https.
          timeout: Seconds to wait before giving up.

      Returns:
          The response body.

      Raises:
          ValueError: If the URL scheme is not supported.
          TimeoutError: If the server does not respond in time.
      """
  ```

- Section rules:
  - Summary: imperative mood ("Return", not "Returns"), one sentence.
  - `Args:` one entry per parameter (`name: description`); types live in the
    signature annotation, not repeated here.
  - `Returns:` describes the value; omit entirely for functions returning
    `None`.
  - `Yields:` works like `Returns:` for generators.
  - `Raises:` one entry per exception type (`ValueError: when ...`).
  - Omit empty sections; never document `self` or `cls`.
- Overrides: add a docstring only when behavior differs from the parent.
- Module docstring: first thing in the file, describing what the module does.
- TODO comments: `TODO` in all caps followed by a colon and an explanation —
  `# TODO: cache results between calls.` — optionally with an owner:
  `# TODO(alice): rewrite this.`

## Typing

- Annotate every function signature: all parameters and the return type.
- Use modern syntax: `list[str]`, `dict[str, int]`, `str | None` — never
  `List`, `Optional`, or `Union` from `typing` for these.
- Prefer precise types; avoid `Any` unless interfacing with untyped code.
- Use `@dataclass` for classes that mostly hold data.
- Use `NamedTuple` for simple immutable record-like structures.
- Keep `# type: ignore` rare and specific: `# type: ignore[import-untyped]`.

## Classes and functions

- Call `super().__init__(...)` in overridden `__init__` methods.
- Use `@property` for computed attributes instead of getter/setter methods.
- Keep functions focused: one job, roughly under 40 lines; extract helpers
  when they grow.
- Use keyword-only arguments (`def f(*, mode, retries=3)`) when a function has
  three or more options, to force clarity at call sites.
- Prefer composition over deep inheritance; inherit only when the child truly
  IS-A the parent.
- Never share mutable state through class attributes.
- Use generators (`yield`) for lazy iteration over large sequences.

## Scripts

- Every executable script MUST define a `main()` function and end with:

  ```python
  if __name__ == "__main__":
      sys.exit(main())
  ```

- `main()` returns an int exit code (0 for success).
- Use `argparse` for command-line interfaces.
- Add the `#!/usr/bin/env python3` shebang when the file is a standalone
  command, and mark it executable.

## Gotchas

- Always run `ruff check --fix` before `ruff format`, then re-run
  `ruff check`. The config ignores COM812/ISC001 because the formatter and
  linter would otherwise fight over trailing commas and implicit string
  concatenation.
- Don't hand-fix E501 by splitting long lines arbitrarily — restructure the
  call or extract a variable; `ruff format` handles most wrapping.
- The `convention = "google"` setting already disables the conflicting
  D203/D213 docstring rules; do not re-enable them.
- When a project has no ruff config, create one (section above) before
  linting. Bare `ruff check` with default settings misses the Google
  docstring convention and most style rules.
