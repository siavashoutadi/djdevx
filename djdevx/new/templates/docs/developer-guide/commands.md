# Commands & Tasks

Everything runs inside the pixi environment. Never call `python` or `pip`
directly — use the tasks defined in `pyproject.toml` or `pixi run`.

## pixi

```bash
pixi run <task>                # run a task from pyproject.toml
pixi run python manage.py ...  # run any command in the environment
pixi shell                     # interactive shell
pixi add <package>             # add a conda dependency
pixi add --pypi <package>      # add a PyPI dependency
pixi add --feature dev <pkg>   # add a dev-only dependency
pixi update                    # refresh the lock file within version ranges
pixi upgrade                   # raise version requirements and upgrade
```

The `pixi` skill under `.agents/skills/pixi/` has the full dependency
workflow.

## Defined tasks

| Task | Command |
| --- | --- |
| `pixi run runserver` | `python manage.py runserver 0.0.0.0:8000` |
| `pixi run migrate` | `python manage.py migrate` |
| `pixi run shell` | `python manage.py shell` |
| `pixi run test` | `python manage.py test` |
| `pixi run docs` | `zensical serve` |
| `pixi run docs-build` | `zensical build --clean` |

## ddx

`ddx` (a.k.a. `djdevx`) scaffolds and manages everything Django-related. Use it
instead of editing generated files.

```bash
# Packages, features, frameworks
ddx packages add <name> [<name> ...]
ddx packages remove <name>
ddx packages list
ddx features add <name>
ddx frameworks add <name>

# Infrastructure
ddx database add <name>        # single active database
ddx cache add <name>
ddx task-queue add <name>
ddx scheduler add <name>
ddx <domain> list

# Code generation
ddx create app --name <app>
ddx create base-model --app <app>
ddx create factory-boy --model <app.Model>
ddx create seed-command --model <app.Model>

# Secrets and config
ddx settings secrets init dev|prod
ddx settings configs init dev|prod

# Local development
ddx dev start
ddx dev up / down / status

# Agent skills
ddx skill list
ddx skill add <name>
ddx skill remove <name>
```

Run `ddx --help` or `ddx <command> --help` for the complete reference. The
`ddx` skill under `.agents/skills/ddx/` summarises the whole CLI.

## Django management commands

Run project management commands through pixi so they use the environment:

```bash
pixi run python manage.py <command>
```

## Git hooks

The project uses [prek](https://github.com/j178/prek) to run the formatters
and linters (ruff, pyupgrade, django-upgrade, djade, ripsecrets, ...) as Git
hooks. Keep them installed so formatting is applied on every commit.
