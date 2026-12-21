# My Skills

A personal collection of [Agent Skills](https://agentskills.io) That I use.
They are reusable instruction sets that give AI coding agents specialized
capabilities for specific tasks.

The skills follow the open
[Agent Skills specification](https://agentskills.io/specification) and are
designed to be imported into most harnesses.

## Skills

| ID                  | Description                                | Status |
| ------------------- | ------------------------------------------ | ------ |
| `python-code-rules` | Python code generation and linting rules   | ready  |
| `sphinx-doc`        | Writing Python documentation with Sphinx   | ready  |
| `rust-code-rules`   | Rust code generation and linting rules     | ready  |
| `markdown-docs`     | Writing and formatting Markdown docs       | ready  |
| `agents-md`         | Writing and maintaining AGENTS.md files    | ready  |
| `skill-creator`     | Creating new Agent Skills                  | ready  |

---

## My Rules

- All skills live under the `skills/` directory, one directory per skill,
  following the layout harnesses expect (e.g. Claude Code's `.claude/skills/`).
- **One skill per directory.** A directory containing a `SKILL.md` is a single
  skill.
- **The skill ID is the directory name** (lowercase kebab-case).
- **IDs must be unique across the repository.** Harnesses resolve skills by ID,
  so use prefix leaf names where needed (e.g. `python-code-rules` vs.
  `rust-code-rules`).
- Inside a skill directory, `SKILL.md` is required. Optional `references/`,
  `scripts/`, and `assets/` subdirectories hold supporting files that agents
  load on demand.

## Installation

Copy or symlink the skill directories into your harness's skills location,
for example `~/.claude/skills/` for Claude Code, or install them from this
repository with
[`npx skills`](https://github.com/vercel-labs/skills):

```bash
npx skills add mateusmd-dev/skills
```

## Skill format

Every `SKILL.md` starts with YAML frontmatter, per the
[specification](https://agentskills.io/specification):

```markdown
---
name: skill-name       # required; must match the leaf directory name
description: ...       # required; what the skill does AND when to use it
---
```

Only skills with a `description` in their frontmatter are advertised to models;
skills without one are invisible until a `description` is added.

## References

- [Agent Skills specification](https://agentskills.io/specification)
- [Best practices for skill creators](https://agentskills.io/skill-creation/best-practices)
- [AGENTS.md open format](https://agents.md/)
