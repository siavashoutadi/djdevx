# Settings & Config

Settings are **modular**: instead of one giant `settings.py`, the project has a
`settings/` package where each concern lives in its own file. Files dropped into
`settings/apps/` are imported automatically.

```
settings/
├── __init__.py        # imports django/*, packages/*, apps/*
├── django/            # core Django settings (base, database, email, ...)
├── packages/          # per-package settings, managed by ddx
├── apps/              # your own app settings  ← add files here
└── utils/
    └── base_settings.py   # AppBaseSettings, the base class for app settings
```

## AppBaseSettings

Every app settings file subclasses `AppBaseSettings` (a pydantic
`BaseSettings`). Declare only the fields that module needs and instantiate it
once at module level.

```python
from typing import Any

from pydantic import SecretStr

from settings.utils.base_settings import AppBaseSettings


class MyAppSettings(AppBaseSettings):
    api_key: SecretStr                 # no default → required (a secret)
    api_timeout: int = 30              # config var with a Python default
    api_endpoint: str = "https://api.example.com"

    @classmethod
    def get_dev_defaults(cls) -> dict[str, Any]:
        return {"api_endpoint": "http://localhost:8000", "api_timeout": 5}

    @classmethod
    def get_devcontainer_overrides(cls) -> dict[str, Any]:
        return {"api_endpoint": "http://web:8000"}


_settings = MyAppSettings()

# Re-export plain values for Django/other modules to import.
API_KEY: str = _settings.api_key.get_secret_value()
API_TIMEOUT: int = _settings.api_timeout
API_ENDPOINT: str = _settings.api_endpoint
```

### Field rules

- A field **with a Python default** is a *config var* — safe to fall back.
- A field **without a Python default** is *required*; pydantic raises
  `ValidationError` at startup if nothing supplies it. Use this for secrets.
- Wrap secret fields in `pydantic.SecretStr` and call
  `.get_secret_value()` only where you truly need the raw string.
- List fields supplied through environment variables must be JSON arrays, e.g.
  `ALLOWED_HOSTS=["127.0.0.1","example.com"]`.

### Class-level defaults

Override these classmethods to provide environment-specific fallbacks:

| Method | When it applies |
| --- | --- |
| `get_dev_defaults()` | Local development (`DEBUG` truthy) |
| `get_devcontainer_overrides()` | On top of dev defaults when `DEVCONTAINER` is set |
| `get_prod_defaults()` | Production (`DEBUG=false`); returns `{}` by default |

Production supplies every required value explicitly, so `get_prod_defaults()`
should stay empty unless a fallback is genuinely safe.

## Source precedence

Values are resolved highest-priority first; the first source that defines a
field wins:

1. `os.environ`
2. `.env` — personal/CI override (gitignored)
3. `.env.ddx` — ddx-generated dev service ports
4. `/run/configs/app-config` — Swarm Config / K8s ConfigMap
5. `/run/secrets/` — Swarm Secret / K8s Secret volume
6. `.secrets/` — local secrets directory (gitignored)
7. `get_dev_defaults()` / `get_devcontainer_overrides()` / `get_prod_defaults()`
8. Field-level Python defaults

`DEBUG` decides dev vs prod: unset means dev (safe on a laptop); production must
set `DEBUG=False` explicitly.

## Secrets

Never commit secrets. Declare them as `SecretStr` fields and manage them with
the CLI:

```bash
ddx settings secrets init dev      # prompt for and write each required secret
ddx settings secrets list dev
ddx settings secrets verify dev
ddx settings secrets init prod
```

Secrets are stored as one file per field under `.secrets/` (dev) so that
pydantic's secrets source can read them. The directory is gitignored.

## Config vars

Config vars are non-secret and can have safe defaults. Generate and validate
the `.env` entries:

```bash
ddx settings configs init dev
ddx settings configs list dev
ddx settings configs verify dev
```

## Adding a new settings file

1. Create `settings/apps/<name>.py`.
2. Subclass `AppBaseSettings` and declare your fields.
3. Instantiate it once at module level and re-export the values you need.
4. Run `ddx settings secrets init` / `ddx settings configs init` if you added
   required fields, then `pixi run migrate` to confirm startup succeeds.

Do **not** edit files in `settings/packages/` — they are generated and managed
by `ddx`.
