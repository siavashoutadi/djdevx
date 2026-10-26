---
name: code-standards
description: >-
  Project-wide code standards, conventions, and a self-contained developer
  guide for this Django project. Use as the reference for coding style, tooling,
  Django patterns, settings and secrets, URLs, commands, and testing.
license: MIT
compatibility: opencode
metadata:
  display_name: Project Standards
  audience: developers
  workflow: coding-standards
---

# Project Standards & Developer Guide

Conventions for writing code in this project, plus a self-contained guide to how
it is put together. They exist to keep the codebase predictable and easy for both
people and agents to work in. Everything you need is in this skill — you do not
need to read anything under `docs/`.

For tool usage, see the sibling skills: **`ddx`** (CLI: packages, apps,
settings, secrets) and **`pixi`** (dependencies, tasks, environments).

## Contents

- [Project structure](project-structure.md) — directories and what they own
- [Settings & config](settings-and-config.md) — modular settings, secrets, config vars
- [URLs](urls.md) — modular URL configuration
- [Commands & tasks](commands.md) — `ddx`, `pixi`, and Django management commands
- [Testing](testing.md) — writing and running tests

## Tooling

| Tool | Role |
| --- | --- |
| Ruff | Linter + formatter (source of truth for line length and import order) |
| pyupgrade | Modernizes Python syntax |
| django-upgrade | Modernizes Django code |
| djade | Formats Django templates |
| ripsecrets | Blocks committed secrets |

These run automatically as Git hooks through
[prek](https://github.com/j178/prek) on every commit. Address findings before
committing; **never** bypass hooks with `--no-verify`.

## Style

- **Python** — the version is pinned in `pyproject.toml`; follow PEP 8.
- **Type hints everywhere** — function signatures, return values, and class
  attributes.
- **Docstrings** for modules, classes, and public functions.
- **Descriptive names over comments.** Comment only non-obvious logic.
- Prefer small, single-responsibility functions and modules.

## Django conventions

- **One concern per module.** Settings live in `settings/`, URLs in `urls/`,
  models in the app's `models.py`.
- **Fat models, thin views.** Put domain logic on models or services; keep views
  focused on request/response handling.
- **Custom user model only** — never reference `django.contrib.auth.User`
  directly. Use `get_user_model()` or `settings.AUTH_USER_MODEL`.
- **Always create migrations** for model changes and commit them next to the
  code. Never edit an already-applied migration.
- **Use `ddx`** for packages, features, frameworks, databases, caches, task
  queues, and schedulers — never hand-edit generated settings or URLs.
- Prefer `path()` over `re_path()` unless a regex is genuinely required.

## Settings and secrets

- Declare configuration as `AppBaseSettings` subclasses in `settings/apps/`.
- Secrets are `SecretStr` fields with no default; config vars have safe defaults.
  Never hardcode or commit secrets — `ripsecrets` will block them.
- Manage secret and config values with `ddx settings secrets` / `ddx settings
  configs`. See [Settings & config](settings-and-config.md) for the full model.

## Templates

- Keep logic out of templates; move it to the view, model, or a template tag.
- Extend the project base template and override blocks rather than copying
  markup.
- Format templates with djade (automatically, via prek).

## Tests

- Every non-trivial behavior change gets a test.
- Use factory_boy factories rather than fixtures. See [Testing](testing.md).
- Name tests so the failure tells you what broke.

## Commits

- Make one logical change per commit with a clear, imperative message.
- Do not commit generated artifacts (`.pixi/`, `site/`, `db.sqlite3`,
  `.secrets/`); they are already gitignored.
- Run the tests and let the hooks pass before committing.
