# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Calendar Versioning](https://calver.org/).

## [26.12.3] - 2026-12-25

### Added

- This CHANGELOG file to hopefully serve as an evolving example of a
  standardized open source project CHANGELOG.
- An em dash ban to the `markdown-docs` skill, with `check_whitespace.py`
  updated to flag em dashes.

### Changed

- Compacted the `agents-md` skill.
- Removed em dashes from `AGENTS.md` and the skill docs.
- Updated `AGENTS.md`.

## [26.12.2] - 2026-12-21

### Fixed

- Markdown formatting in the `rust-code-rules` skill.

## [26.12.1] - 2026-12-20

### Added

- Initial commit: `AGENTS.md`, `README.md`, and the `python-code-rules` skill.
- MIT license (`LICENSE.lic`).
- The `markdown-docs` skill, with `check_markdown.py`, `check_structure.py`,
  and `check_whitespace.py` validation scripts.
- The `sphinx-doc` skill for writing Python documentation with Sphinx.
- The `rust-code-rules` skill.
- The `agents-md` skill for writing and maintaining `AGENTS.md` files.
- The `skill-creator` skill for creating new Agent Skills.
