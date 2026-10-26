---
name: htmx
description: >-
  How to build interactive pages with htmx and django-htmx in this project:
  hx-* attributes, CSRF handling, partial views, response helpers, and
  out-of-band swaps.
license: MIT
compatibility: opencode
metadata:
  display_name: Using htmx
  audience: developers
---

# Using htmx with django-htmx

htmx lets you build interactive interfaces by returning HTML fragments from
the server instead of JSON. `django-htmx` wires htmx into Django: it provides
request/response helpers, CSRF middleware, and template tags.

## Setup in this project

The `django-htmx` package is managed by ddx. Do not edit the base template or
settings by hand to enable it — install it with ddx instead:

```bash
ddx packages add django-htmx
```

The install adds `django_htmx` to `INSTALLED_APPS`, enables the middleware,
and injects the htmx script and CSRF header into the base template. The base
template ends up with:

- `{% load django_htmx %}` at the top.
- `{% htmx_script %}` in the head (loads the htmx library).
- `hx-headers='{"X-CSRFToken": "{{ csrf_token }}"}'` on `<body>` so every htmx
  request carries the CSRF token.

If you need a different htmx version, set it in settings, not by editing the
script tag by hand. See `otel`? No — keep it simple: adjust `DJANGO_HTMX` only
through project settings.

## Core attributes

Use `hx-*` attributes on any element; htmx issues an AJAX request and swaps the
response into the DOM:

- `hx-get` / `hx-post` / `hx-put` / `hx-patch` / `hx-delete` — the request.
- `hx-target` — CSS selector for the element to swap (defaults to the element
  itself).
- `hx-swap` — how to swap (`innerHTML` default; also `outerHTML`, `beforeend`,
  `afterbegin`, `none`).
- `hx-trigger` — the event that triggers the request (defaults to the element's
  natural event, e.g. `click`).
- `hx-indicator` / `hx-disabled-elt` — loading and disabled states.
- `hx-push-url`, `hx-replace-url` — keep the address bar in sync.

```html
<button hx-get="{% url 'todo-list' %}"
        hx-target="#todo-list"
        hx-swap="innerHTML">
  Refresh
</button>
```

## Views and partials

Return a rendered fragment, not a full page, for htmx requests. Detect them
with the request flag provided by the middleware:

```python
from django.shortcuts import render

def todo_list(request):
    todos = todo.objects.all()
    template = "todos/_list.html" if request.htmx else "todos/list.html"
    return render(request, template, {"todos": todos})
```

`request.htmx` is `True` when the request came from htmx.

## CSRF

The base template sets `hx-headers='{"X-CSRFToken": "{{ csrf_token }}"}'` on
`<body>`, so POST/PUT/PATCH/DELETE requests made with htmx carry the token
automatically. Do not add `hx-headers` manually on each element; if you build a
partial that is loaded outside this base template, include the same header
yourself.

## Response helpers

django-htmx ships helpers for common response patterns:

```python
from django_htmx.http import HttpResponseClientRedirect, trigger_client_event

def save(request):
    ...
    # HX-Redirect header: make the browser navigate
    return HttpResponseClientRedirect("/done/")

def refresh(request):
    response = render(request, "partial.html")
    # fire a named event on the client after the swap
    return trigger_client_event(response, "todo:refresh")
```

Other useful helpers: `HttpResponseClientRefresh`, `HttpResponseStopPolling`
(added to a response by a view), and `reswap` / `retarget` for changing the
swap target from the server.

## Out-of-band swaps

Update more than one part of the page from a single response with the `hx-swap-oob`
attribute on the additional elements:

```html
<div id="cart-count" hx-swap-oob="true">{{ cart_count }}</div>
```

## Guidelines

- Keep htmx partials small and named with a leading underscore (for example
  `todos/_list.html`) to distinguish them from full pages.
- Prefer `request.htmx` over custom `HX-Request` header checks.
- Put endpoints used only by htmx under a clearly named view; do not overload
  an API view meant for JSON clients.
- Never hand-edit the generated base template changes made by `ddx packages
  add django-htmx`; remove the package with ddx to undo them.
