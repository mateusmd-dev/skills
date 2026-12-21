---
name: agents-md
description: >
  Writing or updating AGENTS.md files that guide coding agents in a
  repository. Use when creating a new AGENTS.md for a project, or when
  auditing and revising an existing one to keep it accurate.
---

# Agents-md

An `AGENTS.md` is the file that tells a coding agent how to work in a
repository: what the project is, how to build and test it, and which
conventions to follow. Its value comes almost entirely from being **grounded
in evidence**. Every command, path, and rule must be real and current, not
guessed. A wrong command is worse than no command, because agents run what
they read.

## Workflow

1. Investigate the project before writing anything.
2. Draft `AGENTS.md` from real evidence.
3. Validate every command against the project.
4. For an existing file, audit it and make surgical fixes.

## 1. Investigate first

Never write from assumptions. Read the sources that actually define the
project, and quote them rather than paraphrasing:

- Manifests (`package.json`, `pyproject.toml`, `Cargo.toml`, `go.mod`,
  `pom.xml`) for scripts, dependencies, and toolchain versions.
- Task files (`Makefile`, `Taskfile.yml`, `justfile`, `build.gradle`) for the
  real commands.
- CI workflows (`.github/workflows/`, `.gitlab-ci.yml`) for the commands the
  project itself runs.
- Linter and formatter configs (`.eslintrc*`, `ruff.toml`, `.rustfmt.toml`,
  `biome.json`) for the style that is actually enforced.
- `README` and `CONTRIBUTING` for setup steps and contribution rules.

If a command is not defined in one of these real sources, do not document it.
An invented `npm run build` that does not exist is the most common failure.

## 2. Draft the file

Start from this template and delete sections that do not apply. Keep only
what an agent cannot infer from the code alone.

```markdown
# AGENTS.md

This file provides guidance to AI coding agents when working with code in this
repository.

To understand the project's scope, read the [README](README.md) file.

---

## Project overview

<A small section: what the project is and what it does.>

## Core principles

**Less is more. The simplest solution is the best solution.**
**NEVER** push to `main` and **NEVER** force push. **NEVER** commit changes
unless the user asks for you to edit and commit explicited.

<Other sections goes here>

## Living document

Treat this file as living documentation: when a convention here proves wrong or
a new one emerges, update it.

```

The four sections above are the required core. Add these only when they earn
their place:

- **Project structure** — a short map of the directories an agent must know.
- **PR & commit guidelines** — branch, commit message, and review rules.
- **Security** — secrets handling and anything that must never be committed.
- **Deployment** — how the project is shipped.

## 3. Monorepos

In a monorepo, keep the root `AGENTS.md` brief and point to the package-level
files. List each nested file so an agent can load the right one:

| Package        | Instructions             | What it is       |
| -------------- | ------------------------ | ---------------- |
| `packages/api` | `packages/api/AGENTS.md` | HTTP API service |
| `packages/web` | `packages/web/AGENTS.md` | React frontend   |

Only document a package's commands if they are real for that package; a root
`make test` may not cover a nested workspace.

## 4. Update an existing file

When revising, do not rewrite wholesale. Audit against the current state:

1. Re-run the investigation from step 1.
2. Compare each documented command and rule to what the project now does.
3. Fix stale commands and add newly introduced ones.
4. Delete rules that no longer match the code.
5. Keep the file's existing structure and tone.

The goal is a living document that stays true, not a fresh rewrite each time.

## 5. Validate

Before finishing, run the checks below. Each one catches a real failure mode.

- [ ] Every command in the file exists and runs in the project. Run each one.
- [ ] Every referenced path exists.
- [ ] No secret, token, or credential appears anywhere in the file.
- [ ] No section restates something the code already makes obvious.
- [ ] The file is under 500 lines and each section is skimmable.

If a command cannot be verified, remove it. Do not ship a command you have not
seen run.

## Resources

For more information, check [AGENTS.md best practices](https://agents.md/).

## Gotchas

- **Agents auto-run what they read.** Only list commands you have verified,
  and prefer safe, reversible ones. Never document destructive commands as
  routine setup.
- **Never put secrets in `AGENTS.md`.** It is committed and read by every
  agent; treat it as public.
- **The nearest `AGENTS.md` wins.** In nested packages, a file closer to the
  code overrides the root one. Keep the root brief to avoid conflicts.
- **Do not copy the README wholesale.** An `AGENTS.md` is instructions for an
  agent, not marketing copy. Cut anything the agent already knows.
- **Do not document commands missing from the manifests.** If `package.json`
  has no `build` script, there is no `npm run build`.
- **Greenfield projects document intended conventions.** When there is no code
  yet, state the conventions the project will follow, and mark them as the
  plan so later readers know to reconcile them with reality.
