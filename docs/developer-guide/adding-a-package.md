# Adding a Package

Step-by-step guide to adding a new Django package to djdevx. Packages are the
most common installable type — they install a third-party Django package with
optional variants, install-time parameters, and secret generation.

This page focuses on package-specific concerns. Shared concepts (variants,
install params, secrets, hooks, templates, testing) live in
[Common Concepts](creating-an-installable.md).

## Table of Contents

1. [Minimal package](#minimal-package)
2. [pixi_packages edge cases](#pixi_packages-edge-cases)
3. [Declaring dependencies (needs)](#declaring-dependencies-needs)
4. [Conditionally installed dependencies](#conditionally-installed-dependencies)
5. [Install params](#install-params)
6. [Exclusive variants](#exclusive-variants)
7. [Additive variants](#additive-variants)
8. [Secret generators](#secret-generators)
9. [Custom pre/post hooks](#custom-prepost-hooks)
10. [Reverting from the new template (restore_on_remove)](#reverting-from-the-new-template-restore_on_remove)
11. [Package templates directory](#package-templates-directory)
12. [Peer integration](#peer-integration)
13. [Testing](#testing)

---

## Minimal package

```python
# djdevx/providers/packages/whitenoise/__init__.py
from .._base import BasePackage
from djdevx.utils.types.pixi_types import PixiPackageSpec
from .._registry import register


@register
class WhitenoisePackage(BasePackage):
    name: str = "whitenoise"
    display_name: str = "Whitenoise"
    pixi_packages: list[PixiPackageSpec] = [PixiPackageSpec("whitenoise<7")]
```

That's it. No `install()` override needed — the standard lifecycle handles
template copying and tracking. Most packages in `djdevx/providers/packages/` are this
simple (`django-csp`, `django-filter`, `heroicons`, `django-simple-history`,
`drf-spectacular`, ...).

## pixi_packages edge cases

The `name` field of `PixiPackageSpec` is a full pixi package spec, so it can
carry constraints, extras, or even a wheel URL. The other two fields control
the source channel and pixi feature.

```python
# PyPI-only package
PixiPackageSpec("django-snakeoil", kind="pypi")

# Dev-only dependency (installed under the "dev" pixi feature)
PixiPackageSpec("django-debug-toolbar", pixi_feature="dev")

# Version constraint
PixiPackageSpec("django-allauth<66")

# PyPI extras baked into the name
PixiPackageSpec("django-storages[s3,azure,google]", kind="pypi")

# Multiple dependencies on one installable
pixi_packages: list[PixiPackageSpec] = [
    PixiPackageSpec("django-health-check"),
    PixiPackageSpec("psutil", kind="pypi"),
]
```

A wheel URL can even be used as the package name:

```python
PixiPackageSpec(
    "django-sp-admin @ https://github.com/siavashoutadi/.../django_sp_admin-0.1.0-py3-none-any.whl",
    kind="pypi",
)
```

## Declaring dependencies (needs)

When a package requires another installable — even from a different section —
declare it in `needs`. The orchestrator auto-installs unmet needs during
`add` and blocks removal of a dependency while installed dependents exist.

The real-world example is the channels package, which needs the redis cache
(a different installable kind, resolved via `InstallableRef(name, kind)`):

```python
# djdevx/providers/packages/channels/__init__.py
from .._base import BasePackage
from djdevx.installable.models import CACHE, InstallableRef
from djdevx.utils.types.pixi_types import PixiPackageSpec
from .._registry import register


@register
class ChannelsPackage(BasePackage):
    name: str = "channels"
    display_name: str = "Channels"
    pixi_packages: list[PixiPackageSpec] = [
        PixiPackageSpec("channels"),
        PixiPackageSpec("channels-redis<5", kind="pypi"),
        PixiPackageSpec("daphne<5", pixi_feature="dev"),
    ]
    needs: list[InstallableRef] = [InstallableRef(name="redis", kind=CACHE)]
```

With this in place:

- `ddx packages add channels` first runs the full redis cache install if it
  isn't already present (including its docker compose service and secrets).
- `ddx cache remove redis` fails with
  `Cannot remove Redis — required by: Channels. Remove them first.`
  until channels has been removed.

## Install params

For packages that need user input at install time. The richest example is
`django_meta`, which uses boolean gates, defaults, `show_if`, and
`message_before_prompt`:

```python
# djdevx/providers/packages/django_meta/__init__.py
from .._base import BasePackage
from djdevx.utils.types.pixi_types import PixiPackageSpec
from ...utils.installable.types import InstallParam
from .._registry import register


@register
class DjangoMetaPackage(BasePackage):
    name: str = "django-meta"
    display_name: str = "Django Meta"
    pixi_packages: list[PixiPackageSpec] = [PixiPackageSpec("django-meta", kind="pypi")]

    install_params: list[InstallParam] = [
        InstallParam(
            name="site_protocol",
            default="https",
            prompt="Please enter your site protocol (http/https)",
        ),
        InstallParam(
            name="use_og_properties",
            type_=bool,
            default=True,
            prompt="Enable OpenGraph properties (Facebook, LinkedIn, WhatsApp)?",
        ),
        # Gated group: only prompted if configure_facebook is True
        InstallParam(
            name="configure_facebook",
            type_=bool,
            default=False,
            prompt="Do you want to configure Facebook/OpenGraph settings?",
        ),
        InstallParam(
            name="fb_app_id",
            show_if="configure_facebook",
            message_before_prompt="\nGet your App ID from: https://developers.facebook.com/apps/",
            prompt="Enter your Facebook App ID (numeric, e.g., 123456789012345) or leave empty",
        ),
    ]
```

Values from `install_params` are passed to Jinja2 templates as context.

## Exclusive variants

Use `exclusive_variants=True` when variants are mutually exclusive backends.
Each variant has its own `template_path`, so templates live in subdirectories.

```python
# djdevx/providers/packages/django_storages/__init__.py
from .._base import BasePackage
from djdevx.utils.types.pixi_types import PixiPackageSpec
from ...utils.installable.types import Variant
from .._registry import register


@register
class StoragesPackage(BasePackage):
    name: str = "django-storages"
    display_name: str = "Django Storages"
    pixi_packages: list[PixiPackageSpec] = [
        PixiPackageSpec("django-storages[s3,azure,google]", kind="pypi")
    ]
    exclusive_variants: bool = True
    variants: dict[str, Variant] = {
        "s3": Variant(
            name="s3",
            display_name="Amazon S3",
            template_path="s3",
        ),
        "azure": Variant(
            name="azure",
            display_name="Azure Blob Storage",
            template_path="azure",
        ),
        "google": Variant(
            name="google",
            display_name="Google Cloud Storage",
            template_path="google",
        ),
    }
```

```
djdevx/providers/packages/django_storages/templates/
├── s3/
│   └── settings/packages/django_storages_s3.py
├── azure/
│   └── settings/packages/django_storages_azure.py
└── google/
    └── settings/packages/django_storages_google.py
```

Exclusive variants can also declare their own `install_params` per backend —
see `django_anymail`, where the `mailgun` variant collects an `is_europe`
boolean that the other four providers don't need.

## Additive variants

Use `exclusive_variants=False` when users can install multiple variants at
once. `required=True` variants are auto-installed with the parent.
`django_allauth` is the showcase: an account module plus optional mfa and
oidc_provider variants.

```python
# djdevx/providers/packages/django_allauth/__init__.py
from .._base import BasePackage
from djdevx.utils.types.pixi_types import PixiPackageSpec
from ...utils.installable.types import InstallParam, Variant
from .._registry import register
from ...utils.generators import generate_rsa_private_key


@register
class AllauthPackage(BasePackage):
    name: str = "django-allauth"
    display_name: str = "Django Allauth"
    pixi_packages: list[PixiPackageSpec] = [PixiPackageSpec("django-allauth<66")]
    exclusive_variants: bool = False
    variants: dict[str, Variant] = {
        "account": Variant(
            name="account",
            display_name="Account",
            required=True,
            template_path="account",
            install_params=[
                InstallParam(
                    name="email_subject_prefix",
                    prompt="Subject prefix for email messages",
                ),
                InstallParam(
                    name="enable_login_by_code",
                    type_=bool,
                    default=True,
                    prompt="Enable login by code",
                ),
            ],
        ),
        "mfa": Variant(
            name="mfa",
            display_name="MFA (Multi-Factor Authentication)",
            template_path="mfa",
            install_params=[
                InstallParam(name="enable_totp", type_=bool, default=True),
                InstallParam(name="totp_period", type_=int, default=30),
                InstallParam(name="totp_digits", type_=int, default=6),
            ],
        ),
        "oidc_provider": Variant(
            name="oidc_provider",
            display_name="OIDC Provider",
            template_path="oidc_provider",
            secret_generators={
                "idp_oidc_private_key": generate_rsa_private_key,
            },
        ),
    }
```

## Secret generators

For settings templates with `SecretStr` fields that should be auto-generated,
map the field name to a generator. The generator runs when `secrets init dev`
discovers the field and no secret file exists yet.

```python
from djdevx.utils.generators import generate_rsa_private_key

secret_generators: dict[str, Callable] = {
    "idp_oidc_private_key": generate_rsa_private_key,
}
```

Generators can live on the package itself or on individual variants (see the
allauth `oidc_provider` variant above). See
[Secret Generators](creating-an-installable.md#secret-generators) for the full
reference.

## Custom pre/post hooks

Packages commonly override hooks to modify generated files. The convention is
a mutate / revert pair: mutate in `after_copy_templates()`, undo in
`before_pixi_remove()`.

### Modify the user model (django-guardian)

```python
# djdevx/providers/packages/django_guardian/__init__.py
@register
class DjangoGuardianPackage(BasePackage):
    name: str = "django-guardian"
    display_name: str = "Django Guardian"
    pixi_packages: list[PixiPackageSpec] = [PixiPackageSpec("django-guardian")]

    def after_copy_templates(self) -> None:
        self._modify_user_model()

    def before_pixi_remove(self) -> None:
        self._revert_user_model()

    @property
    def _user_model_path(self):
        return self.structure.root / "users" / "models.py"

    def _modify_user_model(self) -> None:
        path = self._user_model_path
        if not path.exists():
            return
        content = path.read_text()
        if "from guardian.mixins import GuardianUserMixin" not in content:
            content = content.replace(
                "from django.contrib.auth.models import AbstractUser",
                "from django.contrib.auth.models import AbstractUser\nfrom guardian.mixins import GuardianUserMixin",
            )
        if "class User(AbstractUser):" in content:
            content = content.replace(
                "class User(AbstractUser):",
                "class User(AbstractUser, GuardianUserMixin):",
            )
        path.write_text(content)

    def _revert_user_model(self) -> None:
        path = self._user_model_path
        if not path.exists():
            return
        content = path.read_text()
        content = content.replace("\nfrom guardian.mixins import GuardianUserMixin", "")
        content = content.replace(
            "class User(AbstractUser, GuardianUserMixin):",
            "class User(AbstractUser):",
        )
        path.write_text(content)
```

Key points:
- Guard with idempotency checks (`if "..." not in content`) so re-runs are safe.
- Revert must be the exact inverse of the mutation (string or regex replace).
- `_base.html` injection is the most common variant of this pattern
  (`django-htmx`, `django-snakeoil`) — see
  [Lifecycle Hooks](creating-an-installable.md#lifecycle-hooks).

### Touch multiple files

`after_copy_templates()` can edit several files — `_base.html`, `.gitignore`,
and `Dockerfile` — and `before_pixi_remove()` must reverse every mutation:

```python
GITIGNORE_BLOCK = "\n# my-package\n/static/css/my-package.css\n"
BUILD_COMMAND = "pixi run --frozen manage.py my_package build && \\"
COLLECTSTATIC_COMMAND = "pixi run --frozen manage.py collectstatic --noinput && \\"


def after_copy_templates(self, step=None) -> None:
    self.add_load_tags("my_package")
    self.add_head_snippet("{% my_package_css %}", before="css/toasts.css")
    self._update_gitignore()
    self._update_dockerfile()

def before_pixi_remove(self, step=None) -> None:
    self.remove_load_tags("my_package")
    self.remove_head_snippet("{% my_package_css %}")
    self._cleanup_gitignore()
    self._cleanup_dockerfile()
```

Key points for this pattern:

- Use the `Installable` base-template helpers for every `_base.html` change
  (see [Base template helpers](creating-an-installable.md#base-template-helpers)).
  Do not hand-roll `str.replace()` calls: another provider may leave a closing
  tag inline or add attributes to it, and ad-hoc removal can corrupt markup.
- Keep load tags in the `{% load %}` line and place head markup with
  `add_head_snippet(...)`; use `before=` when ordering matters and rely on the
  `</head>` fallback when the marker is absent.
- Make file edits exact and idempotent (one named `.gitignore` block, one
  Dockerfile line) so re-runs are safe and uninstall removes only what this
  package added.
- When a Dockerfile command must run before another command, insert it
  relative to that exact command line instead of appending a loose comment.

### Cleanup after pixi remove (django-allauth)

Use `after_pixi_remove()` for cleanup that must happen after the dependency
is gone — for example removing a directory the package created:

```python
def after_pixi_remove(self) -> None:
    import shutil

    shutil.rmtree(self.structure.root / "authentication", ignore_errors=True)
    (self.structure.root / "static" / "css" / "vendor" / "auth.css").unlink(
        missing_ok=True
    )
```

### Reading install context in hooks

Install-time parameter values are available via `self._install_context`:

```python
def after_copy_templates(self) -> None:
    icon_path = self._install_context.get("icon_path", "")
    if icon_path:
        self._generate_icons(icon_path)
```

## Reverting from the new template (restore_on_remove)

When a package **overwrites** a settings file that ships with the generated
project (e.g. `settings/django/database.py`), uninstalling must restore the
original from `djdevx/new/templates/`. Use `restore_on_remove` mapping
`project_rel → template_rel`:

```python
# djdevx/providers/database/postgres/__init__.py
@register
class PostgresDatabase(BaseDatabase):
    name: str = "postgres"
    display_name: str = "PostgreSQL"
    pixi_packages: list[PixiPackageSpec] = [PixiPackageSpec("psycopg2-binary")]
    restore_on_remove: dict[str, str] = {
        "settings/django/database.py": "settings/django/database.py"
    }
```

On full remove, `restore_original_templates()` re-copies the original
template over the modified file.

Prefer not to use this field at all when the behavior can be expressed as an
*additive* file: settings includes (`settings/apps/`), URL includes
(`urls/apps/`), or server extensions (`applications/extensions/`) are dropped
in beside the scaffold and simply deleted on removal. See
[Extensions Architecture](extensions-architecture.md).

## Package templates directory

```
djdevx/providers/packages/<name>/
├── __init__.py
└── templates/
    ├── settings/
    │   └── packages/
    │       └── <name>.py.j2          # → settings/packages/<name>.py
    └── urls/
        └── packages/
            └── <name>.py.j2          # → urls/packages/<name>.py
```

## Peer integration

Packages that ship framework-styled output should **react** to frameworks
instead of depending on them. Declare the interest via `peer_pixi_packages` and
keep the styled overlays inside your own package — never write another
installable's files:

```python
# djdevx/providers/packages/my_styled_pkg/__init__.py
from .._base import BasePackage
from ...utils.installable.types import InstallableRef, FRAMEWORK
from ...utils.installable.pixi_package import PixiPackageSpec
from .._registry import register


@register
class MyStyledPackage(BasePackage):
    name: str = "my-styled-pkg"
    display_name: str = "My Styled Package"
    pixi_packages: list[PixiPackageSpec] = [PixiPackageSpec("my-styled-pkg")]
    peer_pixi_packages: dict[InstallableRef, list[PixiPackageSpec]] = {
        InstallableRef("bootstrap", FRAMEWORK): [],
    }

    def on_peer_added(self, peer, variant=None) -> None:
        # copy my framework-styled overlay over my own base output
        overlay = self.template_dir / "peer_templates" / peer.name
        ...

    def on_peer_removed(self, peer, variant=None) -> None:
        # re-copy my base templates over the styled ones
        ...
```

```
djdevx/providers/packages/my_styled_pkg/templates/
├── settings/packages/my_styled_pkg.py      # base output
└── peer_templates/
    └── bootstrap/                          # overlay applied when bootstrap is present
        └── settings/packages/my_styled_pkg.py
```

Both orders work with one code path: if a framework is already installed, the
engine pulls (`on_peer_added` during your install); if you are already
installed when a framework arrives, it pushes (your hook fires after the
framework's `add()`). Removing the framework unwinds via `on_peer_removed`.
See [Integration Protocol](integration.md) for full semantics.

## Testing

```bash
ddx packages add my-package
ddx packages list                 # verify check mark
ddx packages remove my-package
ddx packages list                 # verify cross mark
```

For packages with variants:

```bash
ddx packages add django-storages -p s3
ddx packages remove django-storages -p s3
```

See [Testing](creating-an-installable.md#testing) for the CLI integration
test pattern and golden-file fixtures.

## Related

- [Common Concepts](creating-an-installable.md) — shared pattern, variants, params, hooks, templates
- [Integration Protocol](integration.md) — peer integration reference
- [Package Architecture](package-architecture.md) — BasePackage details
- [Installable System](installable-system.md) — Shared infrastructure
- [Template System](template-system.md) — Jinja2 rendering conventions
