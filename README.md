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
| `sphinx-doc`        | Writing Python documentation with Sphinx   | draft  |
| `rust-code-rules`   | Rust code generation and linting rules     | draft  |
| `markdown-docs`     | Writing and formatting Markdown docs       | draft  |

---

## My Rules

- Each skill lives in its own directory, grouped by domain.
- **One skill per directory.** A directory containing a `SKILL.md` is a single
  skill.
- **The skill ID is the leaf directory name** (lowercase kebab-case). Grouping
  folders are organizational only and are not part of the ID.
- **IDs must be unique across the repository.** Harnesses resolve skills by ID,
  so `python/code-rules` and `rust/code-rules` would collide. So I used prefix
  leaf names where needed.
- Inside a skill directory, `SKILL.md` is required. Optional `references/`,
  `scripts/`, and `assets/` subdirectories hold supporting files that agents
  load on demand.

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
