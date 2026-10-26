# URLs

URL configuration is **modular**. The root `urls/` package discovers every
`.py` file (except `__init__.py`) under its directories, imports it, and
concatenates each module's `urlpatterns` list. Adding a file registers it — no
manual `include()` wiring.

```
urls/
├── __init__.py        # discovers and aggregates urlpatterns from all files
├── django/            # core Django URLs (admin, media, ...)
├── packages/          # per-package URLs, managed by ddx
└── apps/              # your own app URLs  ← add files here
```

## Adding a URL file

Create `urls/apps/<name>.py` exposing a module-level `urlpatterns` list:

```python
from django.urls import include, path

urlpatterns = [
    path("blog/", include("blog.urls")),
]
```

Django settings reference `urls` as `ROOT_URLCONF`, and `urls/__init__.py`
merges the pieces:

```python
urlpatterns += module.urlpatterns
```

## Conventions

- One file per concern, named after the app or package it wires up.
- Keep a single `urlpatterns` list per module.
- Prefer `include("<app>.urls")` over listing every view in the project file.
- Guard environment-specific routes (debug toolbars, exposed docs) behind a
  settings flag so they never leak into production.
- Files under `urls/packages/` are managed by `ddx`. Put your own routes in
  `urls/apps/`.

## Where your app's URLs live

`ddx create app` scaffolds the app with its own `urls.py` and adds a matching
`urls/apps/<app>.py` that includes it. Edit the app's `urls.py` for its routes;
edit `urls/apps/<app>.py` only if the mount prefix needs to change.
