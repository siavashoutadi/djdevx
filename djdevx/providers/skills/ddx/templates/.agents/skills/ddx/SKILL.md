---
name: ddx
description: >-
  How to use the ddx (djdevx) CLI inside this project. Use when installing or
  removing Django packages, features, frameworks, databases, caches, task
  queues or schedulers; creating Django apps; or managing settings and
  secrets. ddx tracks every install in djdevx.toml and wires up settings,
  URLs, and templates for you, so never edit generated files by hand.
license: MIT
compatibility: opencode
metadata:
  display_name: Using ddx
  audience: developers
  workflow: tool-usage
---

# Using ddx

`ddx` (alias of `djdevx`) is the project's scaffolding and lifecycle tool. It
installs and removes Django integrations, creates apps, manages secrets and
config, and runs the local dev environment. Everything it installs is tracked
in `djdevx.toml`, so removal is clean.

**Rule of thumb:** if a task changes `INSTALLED_APPS`, `MIDDLEWARE`, settings,
URLs, or adds a third-party package, use `ddx` instead of editing files
manually.

## Command reference

### Packages, features, frameworks

```bash
ddx packages add <name> [<name> ...]     # install Django packages
ddx packages remove <name> [<name> ...]
ddx packages list

ddx features add <name>                  # high-level features (PWA, etc.)
ddx features remove <name>
ddx features list

ddx frameworks add <name>                # CSS/JS frameworks
ddx frameworks remove <name>
ddx frameworks list
```

`-p/--provider` selects a variant (e.g. a storage backend or auth provider).
Omit the name to get an interactive picker.

### Infrastructure

```bash
ddx database add <name>        # e.g. postgres (single active database)
ddx cache add <name>           # e.g. redis
ddx task-queue add <name>      # auto-installs its broker
ddx scheduler add <name>
ddx database|cache|task-queue|scheduler remove <name>
ddx <domain> list
```

### Create Django apps and code

```bash
ddx create app --name <app>                  # startapp + urls/apps + settings/apps
ddx create base-model --app <app>            # timestamped abstract base model
ddx create factory-boy --model <app.Model>   # factory_boy factories
ddx create seed-command --model <app.Model>  # seed_all/clean_all management commands
```

### Settings and secrets

```bash
ddx settings secrets init dev|prod     # generate/prompt and write secrets
ddx settings secrets list dev|prod
ddx settings secrets verify dev|prod

ddx settings configs init dev|prod     # prompt/validate non-secret config vars
ddx settings configs list dev|prod
ddx settings configs verify dev|prod
```

### Local development and deployment

```bash
ddx dev start            # settings + migrations + services + runserver
ddx dev runserver
ddx dev up / down / status / credentials
ddx deployment docker-compose generate
```

Run `ddx <command> --help` for the full option list.

## Project layout

```
settings/            # modular Django settings (auto-discovered)
  django/            #   core Django settings
  packages/          #   per-package settings (managed by ddx)
  apps/              #   your own app settings
urls/                # modular URL configs (auto-discovered)
  django/            #   admin, media
  packages/          #   per-package URLs (managed by ddx)
  apps/              #   per-app URLs
applications/        # ASGI/WSGI entry points
templates/  static/  users/
```

`settings/__init__.py` and `urls/__init__.py` import every `.py` file in their
subdirectories that declares the expected symbols, so dropping a file in
`settings/apps/` or `urls/apps/` is all it takes to register it.

## Adding a settings file

Create `settings/apps/<app>.py`, subclass `AppBaseSettings`, and instantiate it
at module level. `SecretStr` fields are treated as secrets (stored in
`.secrets/`); plain fields are config vars (from `.env`/environment).

```python
from typing import Any

from pydantic import SecretStr

from settings.utils.base_settings import AppBaseSettings


class MyAppSettings(AppBaseSettings):
    api_key: SecretStr                      # secret, no default -> required
    api_timeout: int = 30                   # config var with a fallback default
    api_endpoint: str = "https://api.example.com"

    @classmethod
    def get_dev_defaults(cls) -> dict[str, Any]:
        # lowest-priority fallback so the app runs with no .env in dev
        return {"api_endpoint": "http://localhost:8000", "api_timeout": 5}

    @classmethod
    def get_devcontainer_overrides(cls) -> dict[str, Any]:
        # merged over dev defaults when DEVCONTAINER is set
        return {"api_endpoint": "http://web:8000"}

    # production supplies every required value explicitly; get_prod_defaults()
    # returns {} by default and is only for genuinely safe prod fallbacks.


_settings = MyAppSettings()

API_KEY: str = _settings.api_key.get_secret_value()
API_TIMEOUT: int = _settings.api_timeout
API_ENDPOINT: str = _settings.api_endpoint
```

Source priority (highest → lowest): `os.environ` → `.env` → `.env.ddx` →
`/run/configs/app-config` → `/run/secrets/` → `.secrets/` → class defaults
(`get_dev_defaults()` / `get_devcontainer_overrides()` / `get_prod_defaults()`)
→ field-level Python defaults. List values are supplied as JSON, e.g.
`ALLOWED_HOSTS=["example.com"]`.

## Adding a URL file

For an app, create `urls/apps/<app>.py` (or let `ddx create app` do it):

```python
from django.urls import include, path

urlpatterns = [
    path("<prefix>/", include("<app>.urls")),
]
```

Package-provided URLs live in `urls/packages/` and are managed by `ddx`.
Guard environment-specific routes with `settings.django.base.DEBUG`.

## Rules

- Always use `ddx` to add/remove packages, features, frameworks, databases,
  caches, task queues, schedulers, and skills — it keeps `djdevx.toml` and the
  generated files consistent.
- Never hand-edit files under `settings/packages/` or `urls/packages/`, and
  never edit `djdevx.toml` directly.
- Never hardcode secrets. Use `SecretStr` fields and `ddx settings`.
- Put your own configuration in `settings/apps/` and `urls/apps/`.
- Prefer `ddx create app` / `ddx create base-model` over raw `manage.py
  startapp` so URLs, settings, and base models follow project conventions.
