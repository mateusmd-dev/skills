---
name: sphinx-doc
description: >
  Writing Sphinx documentation for Python projects: read the source code,
  write cohesive reStructuredText docs (narrative pages plus an autodoc API
  reference), and validate with a zero-warning build. Use when generating,
  extending, or fixing Sphinx docs (docs/, conf.py, .rst files) for a Python
  codebase, or when asked to document a Python module, package, or script.
---

# Sphinx Docs

Write Sphinx documentation for a Python project in three phases: read the
relevant source code, write cohesive docs from what the code actually does,
then build and fix every warning until the output is clean.

## Hard rules

- **Never modify Python source code.** This skill only writes documentation
  (`docs/`, `conf.py`, `.rst` files). Missing or poor docstrings are
  reported to the user, never fixed in place (see "Docstring gate").
- **Document only the project's own code** — the modules the user points at
  or names. Never document third-party or installed dependencies.
- **The docstring gate is blocking.** If the public API lacks adequate
  docstrings, report the gaps and stop; do not write docs around them
  unless the user explicitly waives the gate.
- **If Sphinx is not available, DO NOT install it. Note this issue to the
  user and stop.**

## Workflow

1. Read the relevant source files and map the public API.
2. Audit docstrings; stop and report if the gate fails.
3. Detect an existing Sphinx setup or create the minimal scaffold.
4. Write narrative pages and the API reference.
5. Build with warnings-as-errors and fix until clean.
6. Report what was written and where the output lives.

## 1. Read the source

- Read every module the user points at, in full — not just its docstrings.
  If the user asked for docs for "the project" without naming modules,
  cover the top-level package's public modules.
- Map the public API: modules, classes, functions, methods, exceptions,
  and module-level constants without a `_` prefix. Private (`_`-prefixed)
  objects are out of scope.
- Understand behavior from the code: arguments and their effects, return
  values, raised exceptions, side effects (files, network, global state).
- Ground narrative examples in real usage: look for tests,
  `if __name__ == "__main__"` blocks, or call sites, and reuse their
  patterns instead of inventing examples.

## 2. Docstring gate

Check every public object mapped in step 1:

- Missing docstring → gap.
- Empty or placeholder docstring (`"""TODO"""`, one vague word) → gap.
- Docstring that contradicts the code (wrong parameters, wrong return
  value, stale behavior) → gap.

If any gap exists:

1. List every gap: file, object, and what is wrong.
2. Report the list to the user and stop the task. Do not write docs and
   do not edit the source.
3. Only continue if the user explicitly waives the gate.

If the gate passes, proceed.

## 3. Sphinx setup: detect or create

Detect an existing setup first: look for `docs/conf.py`, `doc/conf.py`, or
a Sphinx target in a `Makefile` or `pyproject.toml`.

**If a setup exists, extend it.** Never rewrite an existing `conf.py`; add
only what is missing (for example, enable `napoleon` if Google-style
docstrings are not yet rendered).

**If no setup exists, create the minimal scaffold:**

```text
docs/
  conf.py
  index.rst
```

`conf.py` defaults — take `project` and `copyright` from `pyproject.toml`
or the package metadata:

```python
project = "package-name"
extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",  # renders Google-style docstrings
    "sphinx.ext.intersphinx",
    "sphinx.ext.viewcode",
]
exclude_patterns = ["_build"]
```

Keep the template minimal: do not add themes, options, or extensions the
project does not need. Napoleon must be enabled — without it, Google-style
docstrings render as plain text.

`index.rst` gets a toctree listing every page you write:

```rst
Package documentation
=====================

.. toctree::
   :maxdepth: 2

   modules
   api/reference
```

## 4. Write the docs

Structure: one narrative page per module (or per topic the user names),
plus an API reference page per package or module.

Narrative pages answer "what does this do and how do I use it":

- Purpose: what the module or package does and why it exists.
- Usage: import path and a minimal working example (from step 1, not
  invented).
- Behavior: key guarantees, edge cases, and the exceptions callers must
  handle.

API reference pages delegate to autodoc:

```rst
.. automodule:: mypkg.core
   :members:
```

- Use `automodule`, `autoclass`, and `autofunction` (with `:members:` for
  classes) so signatures and docstrings come from the source.
- **Never retype docstrings, signatures, or descriptions into RST.** Autodoc
  pulls them from the source; retyping guarantees drift.
- Cross-reference with `:py:func:`mypkg.core.fetch``, `:class:`Robot``,
  and `:meth:`Robot.move`` instead of repeating names in prose.

Writing conventions:

- Code examples use `.. code-block:: python` for syntax highlighting.
- One H1 (`=` underline) per page; use `----` and `~~~~` consistently
  with the rest of the docs for subsections.
- Every page must be reachable from a toctree; orphan pages produce
  warnings and fail the `-W` build.
- Keep a consistent voice: present tense, imperative mood for instructions.
- reStructuredText details that break builds: a blank line before and
  after every directive, two colons (`::`) introducing a literal block,
  and significant indentation.

## 5. Validation loop

Build with warnings-as-errors:

```bash
sphinx-build -b html -W docs docs/_build/html
```

If the project has a `docs/Makefile`, `make -C docs html` is equivalent;
prefer `sphinx-build` so the loop works in any project.

Fix every warning and re-run until the command exits 0 with no warnings.
Common warnings and their fixes:

- `toctree contains reference to nonexisting document` → create the page
  or remove the entry.
- `document isn't included in any toctree` → add the page to the toctree.
- `duplicate object description` or `duplicate label` → two pages document
  the same object; keep one and cross-reference from the other.
- Undefined reference (a `:py:func:` target not found) → fix the target or
  point it at an existing object.
- autodoc import error → the package is not importable from the build
  environment; add the repo root to `sys.path` in `conf.py` or ask the
  user to install the package in editable mode. Never stub imports just
  to silence the error; `autodoc_mock_imports` is the escape hatch only
  when a heavy dependency is genuinely unavailable.

Then confirm the output exists: `docs/_build/html/index.html`.

If a warning comes from a third-party extension and cannot be fixed, stop
and report it to the user; do not drop `-W` to force a clean build.

## 6. Report

Tell the user:

- Which pages were written or changed.
- The build command and the output location (`docs/_build/html/`).
- Anything skipped, waived, or left for the user — including docstring
  gaps that were found and waived.

## Gotchas

- Without `sphinx.ext.napoleon`, Google-style `Args:`, `Returns:`, and
  `Raises:` sections render as literal text instead of formatted fields.
- autodoc imports every documented module at build time: the package must
  be importable (path setup in `conf.py` or an editable install), or the
  build fails even when the docs themselves are correct.
- `-W` fails the build on any warning, including deprecation warnings from
  extensions; fix what you can and report the rest instead of disabling
  `-W`.
- Every page must be in a toctree; an orphan page is a warning, and with
  `-W` it is a build failure.
- Never duplicate docstring content into RST prose — autodoc renders it,
  and duplicated text drifts on the next source edit.
- Do not document private (`_`-prefixed) objects or third-party packages;
  the audience is users of this project's public API.
- If Sphinx is not installed, do not install it: report the issue to the
  user and stop.
