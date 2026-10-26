# Managing Skills

Skills are reusable, project-scoped instructions for AI coding agents. They
live in `.agents/skills/<name>/SKILL.md` and are loaded automatically by agents
that understand the skill format (for example OpenCode and Claude Code).

`ddx` ships built-in skills and installs the core ones when you scaffold a
project:

| Skill | What it teaches the agent |
|-------|---------------------------|
| `ddx` | How to use the `ddx` CLI: packages, features, apps, settings, secrets, and the rules for generated files |
| `pixi` | How to run tasks, manage the dev/prod environments, and add/update dependencies with `pixi` |
| `code-standards` | The project's structure, settings, URLs, commands, and testing conventions — the project standards guide |

Some skills are **companion** skills: they are installed automatically when the
package they support is installed, rather than for every project. For example,
installing the `django-htmx` package also installs the `htmx` skill. Companion
skills remain independently installed and can be removed on their own.

Skills are **self-contained**: they never depend on the generated `docs/` tree
or on `AGENTS.md`, so an agent can rely on the skill alone. Larger skills use
**progressive disclosure** — a `SKILL.md` hub that points to supporting
Markdown files in the same skill directory, loaded only when needed (for
example `code-standards` ships `project-structure.md`, `settings-and-config.md`,
`urls.md`, `commands.md`, and `testing.md`).

## Usage

```bash
# List available skills and their install status
ddx skill list

# Install a skill
ddx skill add ddx

# Remove a skill
ddx skill remove pixi

# Interactive multi-select (omit the name)
ddx skill add
ddx skill remove
```

## What a skill looks like

Each skill is a directory containing a `SKILL.md` file with a YAML frontmatter
header and Markdown instructions:

```markdown
---
name: ddx
description: How to use the ddx (djdevx) CLI inside this project.
metadata:
  display_name: Using ddx
---

# Using ddx

...instructions...
```

The `SKILL.md` frontmatter (`name`, `description`,
`metadata.display_name`) is what agents read. The same metadata is declared on
the skill's provider class, which is what `ddx skill list` shows. When a skill's
instructions are larger, the same directory may hold additional Markdown files
that `SKILL.md` links to by relative path — agents read them on demand rather
than all at once.

## Tracking

Installed skills are recorded in `djdevx.toml` under a `[skills]` section:

```toml
[skills.ddx]
installed = true
display_name = "Using ddx"
```

`ddx skill add` is idempotent — installing an already-installed skill is a
no-op. `ddx skill remove` deletes the skill directory and its tracking entry.

## Related

- New projects also get an `AGENTS.md` entry point and a developer guide under
  `docs/`, scaffolded by `ddx new`. See
  [Getting Started](getting-started.md).
- For the complete command reference, see the
  [Full Manual](../cli/manual.md).
