# Project Structure

The project uses a **flat layout**: the Django project package lives at the
repository root, next to `manage.py` and `pyproject.toml`.

```
.
├── manage.py
├── pyproject.toml          # pixi workspace: envs, dependencies, tasks
├── djdevx.toml             # tracks everything installed via the ddx CLI
├── AGENTS.md               # entry point for AI coding agents
├── zensical.toml           # documentation site configuration
├── .agents/skills/         # reusable agent skills (code-standards, ddx, pixi)
├── settings/               # modular settings package (auto-discovered)
│   ├── django/             #   core Django settings
│   ├── packages/           #   per-package settings (managed by ddx)
│   └── apps/               #   your own app settings
├── urls/                   # modular URL package (auto-discovered)
│   ├── django/             #   admin, media, ...
│   ├── packages/           #   per-package URLs (managed by ddx)
│   └── apps/               #   per-app URLs
├── applications/           # ASGI/WSGI entry points
├── templates/              # project-wide templates (base, error pages)
├── static/                 # source assets (css, js, images)
├── docs/                   # human-facing documentation site
├── users/                  # the custom user app
└── .devcontainer/          # reproducible dev environment
```

## What is generated vs. what you own

| Path | Owner | Notes |
| --- | --- | --- |
| `settings/packages/`, `urls/packages/` | `ddx` | Do not edit by hand |
| `djdevx.toml` | `ddx` | Updated by every install/remove |
| `.agents/skills/` | `ddx` | Managed with `ddx skill` |
| `settings/apps/`, `urls/apps/` | You | Your app configuration |
| `templates/`, `static/`, `users/` | You | Application code |

## Auto-discovery

`settings/__init__.py` imports every module under `settings/django`,
`settings/packages`, and `settings/apps`. `urls/__init__.py` does the same for
`urls/django`, `urls/packages`, and `urls/apps`. Adding a correctly-shaped file
to one of those directories is all it takes to register it — no manual wiring.

## Environments

`pyproject.toml` defines three pixi environments: `default` and `dev` (with
developer tooling) and `prod` (lean runtime). The Python interpreter and all
dependencies are pinned in `pixi.lock`; commit it alongside `pyproject.toml`.
