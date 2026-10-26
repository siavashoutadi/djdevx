---
name: pixi
description: >-
  How to use pixi in this project: running tasks and Django management
  commands, adding and removing dependencies, working with the dev/prod
  environments, and updating or upgrading packages. Use whenever you need to
  run a command, add a dependency, or refresh the lock file.
license: MIT
compatibility: opencode
metadata:
  display_name: Using pixi
  audience: developers
  workflow: tool-usage
---

# Using pixi

This project is a pixi workspace defined in `pyproject.toml`. pixi manages the
Python interpreter, conda and PyPI dependencies, and the task shortcuts — there
is no separate virtualenv to activate.

```bash
pixi run <task>                 # run a task from [tool.pixi.feature.*.tasks]
pixi run python manage.py ...   # run any command inside the environment
pixi shell                      # interactive shell with the environment active
```

## Environments

The workspace defines `default`, `dev`, and `prod` environments
(`[tool.pixi.environments]`). `default` and `dev` include the `dev` feature
(dev tools); `prod` is lean. Dependencies added without a feature go to the
default feature; dev-only tools use the `dev` feature.

Common tasks (see `pyproject.toml`):

```bash
pixi run migrate
pixi run runserver
pixi run shell
pixi run docs          # serve the documentation site (zensical)
pixi run docs-build    # build the docs site
```

## Adding and removing dependencies

```bash
pixi add <package>                    # add a conda dependency
pixi add --pypi <package>             # add a PyPI dependency
pixi add --feature dev <package>      # add to the dev feature
pixi add --pypi --feature dev <package>

pixi remove <package>                 # remove a dependency
pixi remove --feature dev <package>
pixi remove --pypi <package>
```

**Django packages are the exception:** install and remove them through `ddx`
(see the `ddx` skill) — `ddx` also wires up settings, URLs, and templates.
Use raw `pixi add` only for general tooling that no ddx integration covers.

## Installing and inspecting

```bash
pixi install                 # solve + install (updates the lock file if needed)
pixi install --locked        # fail if the lock file is out of date
pixi reinstall               # force reinstall the environments
pixi lock                    # update the lock file without installing
pixi list                    # list installed packages
pixi tree                    # show the dependency tree
pixi info                    # environment and platform information
```

## Updating dependencies

Two different operations — pick deliberately:

```bash
pixi update                  # update all deps to newer versions that still
pixi update <package>        # satisfy the existing version requirements
                             # (refreshes the lock file, keeps ranges)

pixi upgrade                 # loosen requirements and upgrade manifest + lock
pixi upgrade <package>       # bump a specific package to the latest
```

- Use `pixi update` for routine lock-file refreshes that stay within your
  declared version ranges.
- Use `pixi upgrade` when you intentionally want to raise the version
  requirements in `pyproject.toml`.
- Add `--dry-run` (`-n`) to preview, and `--environment <name>` / `--feature
  <name>` to scope an update.

After changing dependencies, run the test suite and `ddx dev start` to confirm
the environment still works.

## Rules

- Run project commands through `pixi run` so they use the locked environment.
- Commit `pyproject.toml` and `pixi.lock` together.
- Use `pixi add`/`pixi remove` for generic tooling; use `ddx` for anything that
  configures Django.
- Do not edit `pixi.lock` by hand — use `pixi lock`/`pixi update`.
