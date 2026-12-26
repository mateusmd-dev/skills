# AGENTS.md

This file provides guidance to AI coding agents when working with code in this
repository.

To understand the project's scope, read the [README](README.md) file.

## Core principles

- **Smallest effective change.** The simplest solution is the best solution.
- **Evidence over assumptions.** Verify commands and paths before relying
  on them. Investigate the sources when something is undocumented.
- **Never commit, push, or force-push unless the user asks explicitly.**

## Structural rules

- One skill per directory: a directory containing `SKILL.md` is exactly one
  skill.
- The Markdown body holds the instructions. Keep each `SKILL.md` under 500 lines
  and ~5,000 tokens; move detailed material into `references/` files with
  explicit "load when…" triggers (progressive disclosure).
- All skills live directly under `skills/` (the layout harnesses expect);
  there are no grouping folders.
- The **directory name is the skill ID**: lowercase kebab-case, 1–64
  characters, no leading/trailing/consecutive hyphens.
- **IDs must be unique across the whole repository** (harnesses resolve skills
  by ID, so colliding leaf names silently override each other). Prefix names
  when two domains would otherwise clash.
- Required frontmatter in every `SKILL.md`:
  - `name`: must match the directory name exactly.
  - `description`: states what the skill does **and when to use it**, including
    keywords that help agents recognize relevant tasks. Skills without a
    description are never advertised to models.
- When adding, removing, or renaming a skill, update the Skills table in
  README.md.
- Record notable changes in `CHANGELOG.md`: use the Keep a Changelog format
  with Calendar Versioning, and add entries under the current release heading.

## Authoring skills

Follow the
[best practices](https://agentskills.io/skill-creation/best-practices):

1. Create `skills/<skill-id>/SKILL.md` with valid frontmatter (`name` matching
   the directory, a description stating what the skill does and when to use it).
2. Draft the instructions grounded in real expertise: extract patterns from
   actual tasks and project artifacts, not generic advice:
   - **Add what the agent lacks, omit what it knows.** Include project
     conventions, domain procedures, specific tools/APIs, and non-obvious edge
     cases. Cut generic explanations the model already knows. If removing a
     sentence changes nothing, remove it.
   - **Calibrate prescriptiveness to fragility.** Be prescriptive where
     consistency or a fixed sequence matters; explain the *why* and give freedom
     where multiple valid approaches exist.
   - **Provide defaults, not menus.** Pick one default tool/approach and mention
     alternatives briefly as escape hatches.
   - **Favor procedures over declarations.** Teach a reusable approach for a
     class of problems, not the answer to one specific instance.
   - **Use high-value patterns where useful:** Gotchas sections (concrete
     corrections to mistakes the agent would otherwise make), output templates,
     checklists for multi-step workflows, and validation loops.
   - **Show concrete load triggers** when moving detail into `references/`,
     e.g. "Read `references/api-errors.md` if the API returns a non-200
     status."
3. Run the skill against real tasks and feed corrections back into it. When the
   user corrects agent behavior on a real task, add the correction to that
   skill's Gotchas section.
4. Add a row to the Skills table in [README.md](README.md).

## Validation

Validate a skill directory against the specification with:

```bash
skills-ref validate ./skills/<skill-id>
```

## Living document

Treat this file as living documentation: when a convention here proves wrong or
a new one emerges, update it.
