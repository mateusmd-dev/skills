---
name: agents-md
description: >
  Writing or updating AGENTS.md files that guide coding agents in a
  repository. Use when creating a new AGENTS.md for a project, or when
  auditing and revising an existing one to keep it accurate.
---

# Agents-md

An `AGENTS.md` tells a coding agent how to work in a repository: what the
project is, how to build and test it, and which conventions to follow. Its
value comes almost entirely from being **grounded in evidence**: a wrong
command is worse than no command, because agents run what they read. For
more, see [AGENTS.md best practices](https://agents.md/).

## Investigate first

Never write from assumptions. Read the sources that actually define the
project:

- Manifests and task files (`package.json`, `pyproject.toml`, `Makefile`,
  `justfile`) for scripts, dependencies, and the real commands.
- CI workflows (`.github/workflows/`, `.gitlab-ci.yml`) for the commands
  the project itself runs.
- Linter and formatter configs (`ruff.toml`, `biome.json`,
  `.rustfmt.toml`) for the style that is actually enforced.
- `README` and `CONTRIBUTING` for setup steps and contribution rules.

If a command is not defined in one of these sources, do not document it.

## Draft the file

Start from this template:

```markdown
# AGENTS.md

This file provides guidance to AI coding agents when working with code in
this repository.

To understand the project's scope, read the [README](README.md) file.

## Core principles

- **Smallest effective change.** The simplest solution is the best solution.
- **Evidence over assumptions.** Verify commands and paths before relying
  on them. Investigate the sources when something is undocumented.
- **Never commit, push, or force-push unless the user asks explicitly.**

<add any sections here>

## Living document

Treat this file as living documentation: when a convention here proves
wrong or a new one emerges, update it.
```

Keep only what an agent cannot infer from the code alone. Add sections
such as **Project structure**, **PR & commit guidelines**, **Security**, or
**Deployment** only when they earn their place.

## Keep it short

A large `AGENTS.md` stops being read carefully and starts being skimmed;
every line competes for the agent's attention.

- Target under 100 lines; treat 150 as a hard ceiling.
- Every section must earn its place: cut anything the agent can infer from
  the code, the README, or common sense.
- If a topic needs more room, move the detail to a separate doc (for
  example `docs/CONTRIBUTING.md`) and link to it instead of growing this
  file.

## Update an existing file

Do not rewrite wholesale. Re-run the investigation, compare every
documented command and rule against the current state, replace stale
commands, delete rules that no longer match the code, and keep the file's
existing structure and tone.

## Monorepos

Keep the root `AGENTS.md` brief and point to the package-level files so an
agent can load the right one:

| Package        | Instructions             | What it is       |
| -------------- | ------------------------ | ---------------- |
| `packages/api` | `packages/api/AGENTS.md` | HTTP API service |
| `packages/web` | `packages/web/AGENTS.md` | React frontend   |

## Validate

Before finishing, run the checks below:

- [ ] Every command in the file exists and runs in the project. Run each
  one.
- [ ] Every referenced path exists.
- [ ] No secret, token, or credential appears anywhere in the file.
- [ ] No section restates something the code already makes obvious.
- [ ] The file is under 100 lines (hard ceiling 150) and each section is
  skimmable.

## Gotchas

- **Agents auto-run what they read.** Only list verified, safe, reversible
  commands; never document destructive commands as routine setup. If a
  command cannot be verified, remove it.
- **Never put secrets in `AGENTS.md`.** It is committed and read by every
  agent; treat it as public.
- **The nearest `AGENTS.md` wins.** In nested packages, a file closer to
  the code overrides the root one. Keep the root brief to avoid conflicts.
- **Do not copy the README wholesale.** An `AGENTS.md` is instructions for
  an agent, not marketing copy. Cut anything the agent already knows.
- **Greenfield projects document intended conventions.** When there is no
  code yet, state the conventions the project will follow, and mark them
  as the plan so later readers know to reconcile them with reality.
