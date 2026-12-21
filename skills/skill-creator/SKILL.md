---
name: skill-creator
description: >
  Creating new Agent Skills end to end: gathering real expertise,
  scoping, drafting SKILL.md per the Agent Skills specification,
  validating, and iterating. Use when the user wants to create,
  author, or improve a skill, or to turn runbooks, project docs, or
  repeated corrections into reusable agent instructions, even if they
  don't explicitly say "skill".
---

# Skill Creator

A skill is a directory containing a `SKILL.md`: YAML frontmatter plus
Markdown instructions that an agent loads when a task matches the
skill's description. This skill walks you through creating one, from
gathering source material to validating and iterating the draft.

Every rule below is explicit and self-contained; every skill you
create MUST follow them. The source guides are:
[Best practices for skill creators][best-practices] and the
[Agent Skills specification][spec]: consult them when a rule needs
more context.

## Workflow

Progress:
- [ ] Step 1: Gather real expertise
- [ ] Step 2: Define the scope
- [ ] Step 3: Draft `SKILL.md`
- [ ] Step 4: Validate the draft
- [ ] Step 5: Refine with real execution

## Step 1: Gather real expertise

Never draft a skill from general knowledge alone. The result is vague,
generic procedures ("handle errors appropriately") instead of the
specific patterns, edge cases, and conventions that make a skill
valuable. Feed domain-specific context into the process from two
sources.

### Extract from a hands-on task

Complete a real task with the user first, then extract the reusable
pattern. Pay attention to:

- Steps that worked: the sequence of actions that led to success.
- Corrections the user made: where they steered the approach
  ("use library X instead of Y", "check for edge case Z").
- Input/output formats: what the data looked like going in and out.
- Context you provided: project-specific facts and constraints the
  agent did not already know.

### Synthesize from existing project artifacts

When a body of existing knowledge exists, distill the skill from it:

- Internal documentation, runbooks, and style guides.
- API specifications, schemas, and configuration files.
- Code review comments and issue trackers: recurring concerns and
  reviewer expectations.
- Version control history, especially patches and fixes.
- Real-world failure cases and their resolutions.

Project-specific material beats generic references: a skill
synthesized from a team's actual incident reports outperforms one
synthesized from a generic "best practices" article.

## Step 2: Define the scope

Decide what a skill covers the way you decide what a function does:
encapsulate a coherent unit of work that composes with other skills.

- Too narrow: several skills must load for a single task, risking
  overhead and conflicting instructions.
- Too broad: hard to activate precisely; the agent struggles to
  extract what is relevant.

Example: "query the database and format the results" is one coherent
unit; adding database administration to it is too much.

## Step 3: Draft `SKILL.md`

### Structure and format

- The directory name is the skill ID: lowercase kebab-case, 1-64
  characters, unique among installed skills.
- Frontmatter requires `name`, matching the directory name exactly,
  and `description`: what the skill does AND when to use it, at most
  1024 characters. Skills without a description are never advertised
  to models.
- Keep the body under 500 lines and ~5,000 tokens: only the core
  instructions the agent needs on every run.
- Optional subdirectories: `references/` for on-demand detail,
  `scripts/` for tested helper code, and `assets/` for templates and
  other output files.

### Progressive disclosure

Move detailed material into `references/` and tell the agent *when*
to load each file:

- Good: "Read `references/api-errors.md` if the API returns a non-200
  status code."
- Bad: "See `references/` for details."

A reference file without a load trigger is dead weight: the agent
will not know when to read it.

### Write only what the agent lacks

For each piece of content, ask: "Would the agent get this wrong
without this instruction?" If no, cut it. Do not explain what a PDF
is, how HTTP works, or what a database migration does. Include
project conventions, domain procedures, specific tools and APIs, and
non-obvious edge cases.

If removing a sentence changes nothing, remove it. If the agent
handles the whole task well without the skill, the skill adds no
value.

### Calibrate control to fragility

Match the specificity of your instructions to how fragile the task is:

- **Give freedom** when multiple approaches are valid and the task
  tolerates variation. Explain *why*: an agent that understands the
  purpose behind an instruction makes better context-dependent
  decisions.
- **Be prescriptive** when operations are fragile, consistency
  matters, or a sequence must be exact. Give the exact command and
  say not to modify it.

Most skills mix both; calibrate each part independently.

### Provide defaults, not menus

When several tools could work, pick one default and mention
alternatives briefly as escape hatches:

```markdown
Use pdfplumber for text extraction. For scanned PDFs that need OCR,
use pdf2image with pytesseract instead.
```

### Favor procedures over declarations

Teach how to approach a class of problems, not the answer to one
instance. Specific details are fine — output templates, constraints
like "never output PII", tool-specific instructions — but the
*approach* must generalize.

### High-value patterns

Use the patterns that fit the task; not every skill needs all of
them.

**Gotchas.** The highest-value content in many skills: concrete
corrections to mistakes the agent would otherwise make, and
environment-specific facts that defy reasonable assumptions. Keep
them in `SKILL.md` so the agent reads them before hitting the
situation:

```markdown
## Gotchas

- The `users` table uses soft deletes. Queries must include
  `WHERE deleted_at IS NULL` or results will include deactivated
  accounts.
- `/health` returns 200 while the web server runs, even if the
  database is down. Use `/ready` for full service health.
```

**Templates for output format.** Provide a concrete template instead
of describing the format in prose; agents pattern-match well against
concrete structures. Keep short templates inline; move longer or
conditional ones to `assets/`.

**Checklists for multi-step workflows.** An explicit checklist keeps
the agent on track when steps have dependencies or validation gates:

```markdown
- [ ] Step 1: Analyze the form (run `scripts/analyze_form.py`)
- [ ] Step 2: Validate the mapping (`scripts/validate_fields.py`)
- [ ] Step 3: Fill the form and verify the output
```

**Validation loops.** Instruct the agent to validate its own work:
do the work, run a validator (a script, a checklist, or a
self-check), fix the issues, and repeat until validation passes.

**Plan-validate-execute.** For batch or destructive operations:
produce a structured intermediate plan, validate it against a source
of truth, and only then execute. The validator must report specific
errors ("Field 'signature_date' not found — available fields:
customer_name, order_total") so the agent can self-correct.

**Bundled scripts.** When the agent independently reinvents the same
logic every run — parsing a format, building a chart, validating
output — write one tested script and bundle it in `scripts/`.

### The description field

The description carries the entire burden of triggering: at startup,
agents see only each skill's `name` and `description`.

- Use imperative phrasing: "Use this skill when..." not "This skill
  does...".
- Focus on user intent, not implementation.
- Be pushy: explicitly list contexts where the skill applies,
  including cases where the user does not name the domain directly.
- Keep it concise: a few sentences, at most 1024 characters.

To test triggering, write about 20 eval queries: 8-10 that should
trigger and 8-10 that should not, where the negatives are near-misses
that share keywords but need something different. Run each query a
few times, compute a trigger rate, and revise. Fix the general
categories behind the failures, not the keywords of the failed
queries themselves: matching keywords overfits.

## Step 4: Validate the draft

Verify every item before finishing:

- [ ] `name` matches the directory name exactly.
- [ ] `description` states what the skill does AND when to use it,
  under 1024 characters.
- [ ] Body under 500 lines and ~5,000 tokens.
- [ ] No content the agent already knows; every instruction earns its
  place.
- [ ] Every reference file has an explicit "load when" trigger.
- [ ] Every command, path, and script is real and tested, not
  invented.
- [ ] Gotchas contain concrete corrections, not generic advice.
- [ ] Prescriptiveness matches fragility throughout.
- [ ] Scope is one coherent unit, not a grab bag.

## Step 5: Refine with real execution

The first draft usually needs refinement. Run the skill against real
tasks and feed the results back — all of them, not just failures. Ask
what triggered false positives, what was missed, what could be cut.

Read agent execution traces, not just final outputs. Unproductive
steps usually mean one of:

- Instructions too vague: the agent tries several approaches before
  finding one that works.
- Instructions that do not apply: the agent follows them anyway.
- Too many options presented without a clear default.

Every time the agent makes a mistake you correct, add the correction
to the Gotchas section: the most direct way to improve a skill
iteratively. One execute-then-revise pass noticeably improves
quality; complex domains benefit from several.

## Resources

- [Best practices for skill creators][best-practices]: the source of
  the rules above.
- [Agent Skills specification][spec]: frontmatter format, directory
  layout, and progressive disclosure.
- [Evaluating skill output quality][eval]: test cases, assertions,
  and grading.
- [Optimizing skill descriptions][desc]: the trigger-eval loop in
  detail.

[best-practices]: https://agentskills.io/skill-creation/best-practices
[spec]: https://agentskills.io/specification
[eval]: https://agentskills.io/skill-creation/evaluating-skills
[desc]: https://agentskills.io/skill-creation/optimizing-descriptions

## Gotchas

- A skill without a `description` is invisible: it is never
  advertised to models, so it never triggers.
- Overly comprehensive skills hurt more than they help: the agent
  struggles to extract what is relevant and pursues paths triggered
  by instructions that do not apply.
- Every token in a skill competes with conversation history and other
  skills for the agent's attention; concision is a feature.
- Inventing commands or paths is the most common failure: agents run
  what they read. Test every command before documenting it.
- A reference file without an explicit load trigger never gets read;
  pair each one with a concrete condition.