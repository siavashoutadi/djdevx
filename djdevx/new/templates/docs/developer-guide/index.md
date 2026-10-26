# Developer Guide

This guide explains how the project is structured and the conventions to
follow. It is written for both humans and AI agents. Jump to the page for your
task, or start from the [home page](../index.md).

## Contents

| Page | What it covers |
| --- | --- |
| [Project Structure](project-structure.md) | The directories and how they fit together |
| [Settings & Config](settings-and-config.md) | Modular settings, secrets, and config vars |
| [URLs](urls.md) | Modular URL configuration |
| [Commands & Tasks](commands.md) | `ddx`, `pixi`, and Django management commands |
| [Testing](testing.md) | Writing and running tests |
| [Code Standards](code-standards.md) | Style, tooling, and conventions |

## The short version

- The project is a **pixi workspace** (see `pyproject.toml`). Run everything
  with `pixi run <task>`.
- Use the **`ddx` CLI** to add and remove Django packages, features,
  frameworks, databases, caches, task queues, and schedulers. `ddx` keeps
  `djdevx.toml`, settings, and URLs consistent.
- **Settings and URLs are modular**: files dropped into `settings/apps/` and
  `urls/apps/` are picked up automatically.
- **Secrets never live in code.** Declare them as `SecretStr` fields and
  manage them with `ddx settings secrets`.

For a quick orientation in the terminal:

```bash
pixi run migrate     # apply database migrations
pixi run runserver   # start the development server
pixi run test        # run the test suite
pixi run docs        # serve this documentation
```
