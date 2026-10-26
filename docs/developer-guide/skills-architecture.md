# Skills Architecture

Skills are reusable, project-scoped instructions for AI coding agents. `ddx`
ships a set of built-in skills and installs them into a project's
`.agents/skills/` directory. Skills are **installables** — they use the same
lifecycle, registry, tracking, and CLI machinery as packages, features, and the
other provider categories.

## Layout

Skills live under `djdevx/providers/skills/`:

```
djdevx/providers/skills/
├── __init__.py          # domain_app CLI (add/remove/list)
├── _base.py             # BaseSkill (Provider subclass, SKILL kind)
├── _registry.py         # SKILL_REGISTRY and @register
├── bootstrap.py         # default-skill selection + bootstrap install
├── ddx/
│   ├── __init__.py      # DdxSkill provider
│   └── templates/.agents/skills/ddx/SKILL.md
├── pixi/
│   ├── __init__.py
│   └── templates/.agents/skills/pixi/SKILL.md
├── code-standards/
│   ├── __init__.py
│   └── templates/.agents/skills/code-standards/
│       ├── SKILL.md
│       ├── project-structure.md
│       ├── settings-and-config.md
│       ├── urls.md
│       ├── commands.md
│       └── testing.md
└── htmx/
    ├── __init__.py
    └── templates/.agents/skills/htmx/SKILL.md
```

Each skill is a provider module (`<name>/__init__.py`) that subclasses
`BaseSkill` and is decorated with `@register`. Its files are shipped under
`templates/` mirroring their destination in the project, exactly like every
other installable, so the standard scaffolding flow copies
`templates/.agents/skills/<name>/…` to `<project>/.agents/skills/<name>/…`.

## Kind and provider

`djdevx/installable/models.py` defines the `SKILL` kind:

```python
SKILL = InstallableKind("skill", Section.SKILLS)
```

It is included in `KIND_BY_SECTION`, so skill installables resolve their own
`InstallableRef` and participate in dependency/peer lookups. `provider.py`
re-exports `SKILL_KIND`. `providers/skills/_base.py` pins it:

```python
class BaseSkill(Provider):
    kind = SKILL_KIND
```

A skill provider declares its metadata as class attributes:

```python
@register
class DdxSkill(BaseSkill):
    name: str = "ddx"
    display_name: str = "Using ddx"
    description: str = "How to use the ddx CLI inside this project. …"
```

`display_name` and `description` are shown by the CLI; the `SKILL.md`
frontmatter (`name`, `description`, `metadata.display_name`) is what agents
read. Keep the two in sync.

## Registry and CLI

`_registry.py` builds `SKILL_REGISTRY`, a `Registry[BaseSkill]` keyed by kind
name (`"skill"`). `providers/skills/__init__.py` wires the CLI through the
generic factory:

```python
app = domain_app(
    BaseSkill,
    label="Skill",
    registry=SKILL_REGISTRY,
    discover_path=__path__,
    discover_name=__name__,
    supports_multi=True,
    require_project=True,
)
```

This produces `ddx skill list`, `ddx skill add [NAMES …]`, and
`ddx skill remove [NAMES …]`. `supports_multi=True` enables the checkbox
multi-select; `require_project=True` makes every command print a friendly
message and exit non-zero outside a djdevx project.

## Companion skills: the `skills` field

Every installable has a `skills: list[str]` field (see
`InstallableConfig`). A package, feature, or framework author lists the agent
skills their item should pull in:

```python
@register
class DjangoHtmxPackage(BasePackage):
    name: str = "django-htmx"
    skills: list[str] = ["htmx"]
```

Installing the item auto-installs the named skills. The link is **weak**:
removing the item does **not** remove the skills, and the skills stay
independently addable/removable. This contrasts with `needs`, which is a hard
dependency (auto-installed first *and* blocks removal of the dependency).

`orchestrator._auto_install` runs both, at the same point:

```python
_auto_install_needs(installable.needs, verbose)   # hard
_auto_install_skills(installable.skills, verbose)  # weak, skips unknown names
```

Skill names are normalized (`_` → `-`) by a field validator, matching how
`needs` refs are normalized.

## Installing built-ins in `ddx new`

`providers/skills/bootstrap.py` owns bootstrap installation. It selects default
skills (`BaseSkill.default_install is True`) and calls the orchestrator's
`add_installable` for each inside the target project root. Companion skills
(`default_install = False`) are not installed by `ddx new`; they are pulled in
on demand via another installable's `skills` field.

The helper uses `contextlib.chdir(project_root)` because installables resolve
the project from the current working directory. The CLI layer
(`providers/skills/__init__.py`) stays wiring-only; `ddx new` depends on the
bootstrap module, not the CLI module.

## Tracking

Skills are tracked in `djdevx.toml` under `Section.SKILLS` (`"skills"`):

```toml
[skills.ddx]
installed = true
display_name = "Using ddx"
```

## Self-contained skills with progressive disclosure

A skill must be **self-contained**: it may only reference files inside its own
`.agents/skills/<name>/` directory. It must never link to the generated
project's `docs/` tree or to `AGENTS.md`, because those are human-facing
artifacts that may be edited or removed independently of the skill. A test
enforces this.

Larger skills use **progressive disclosure**: `SKILL.md` is a hub that indexes
supporting Markdown files (`[file.md](file.md)`) in the same directory. Agents
load the hub first and read the supporting file that matches the task.
`code-standards` uses this pattern.

Because skill files are copied verbatim (plain `.md`, not `.j2`), they can
contain template syntax such as `{{` / `{%` without being rendered. J2 is only
used when a skill file genuinely needs project context.

## Adding a built-in skill

1. Create `providers/skills/<name>/__init__.py`:

   ```python
   """<name> skill — <one-line summary>."""

   from .._base import BaseSkill
   from .._registry import register


   @register
   class MySkill(BaseSkill):
       name: str = "<name>"
       display_name: str = "Friendly Name"
       description: str = "When and how to use this skill."
   ```

2. Create
   `providers/skills/<name>/templates/.agents/skills/<name>/SKILL.md` with
   frontmatter:

   ```markdown
   ---
   name: <name>
   description: When and how to use this skill.
   metadata:
     display_name: Friendly Name
   ---

   # …
   ```

   Add supporting Markdown files alongside `SKILL.md` if the skill needs them.

3. That's it — discovery registers the provider at import time, it appears in
   `ddx skill list`, and `ddx new` installs it for new projects.

## Generated-project integration

`ddx new` (in `djdevx/new/__init__.py`):

1. Installs `zensical` into the `dev` pixi feature (PyPI-only) and defines the
   `docs` / `docs-build` / `test` dev tasks in `pyproject.toml.j2`.
2. Scaffolds `AGENTS.md`, `zensical.toml`, and the `docs/` developer guide from
   templates under `djdevx/new/templates/`.
3. Calls `install_all_builtin_skills(dest_dir, step=step)` from
   `providers/skills/bootstrap.py` so default skills land in the initial
   commit.
