# Plan: `ddx skill` subcommand + self-contained agent skills

## Goal

Add a `ddx skill` command group (`add` / `remove` / `list`) that installs
reusable AI-agent skills into a djdevx-managed Django project, ship built-in
skills, and make `ddx new` scaffold an `AGENTS.md` plus a zensical-powered
developer guide.

**Core principle (revised):** built-in skills are **self-contained** — a skill
must never depend on the generated `docs/` site. All code standards and project
guidance live inside the skill itself, using **progressive disclosure**
(a `SKILL.md` hub that references supporting files in the same skill
directory). The generated docs still exist for humans; they are a parallel,
human-facing copy.

## Decisions

- **Skills** shipped by default: `ddx`, `pixi`, and `code-standards`.
- **`code-standards`** is a *full, self-contained project guide* (structure,
  settings/config, URLs, commands, testing, standards) using progressive
  disclosure — multiple files referenced from `SKILL.md`. No `docs/` links.
- **`ddx` / `pixi`** remain focused tool-usage skills and stay self-contained.
- **Skills must never link to `docs/` or `AGENTS.md`.** Enforced by a test.
- The generated project still scaffolds an `AGENTS.md`, `zensical.toml`, and a
  full `docs/` developer guide. `AGENTS.md` routes **agents to the skills**
  first (docs kept as a human-facing reference). Docs duplicate the skill
  content by design (accepted drift).
- **Skill layout:** skills are installables under `djdevx/providers/skills/<name>/`
  (same factory pattern as packages/features/etc.), each shipping its files via
  `templates/.agents/skills/<name>/`. Registry: `SKILL_REGISTRY`; kind: `SKILL`.
- The repo's own `.agents/skills/djdevx-standards/` is **out of scope** and
  stays as the original thin hub linking `docs/` (it is agent tooling for
  developing djdevx, not shipped to target projects).
- Install destination: `<project>/.agents/skills/<name>/` (whole dir copied).
- **Out of scope**: CI/CD, deployment, publishing for generated projects.

## Part A — `ddx skill add/remove/list`  (done)
- `Section.SKILLS`; `ProjectStructure.skills_dir`.
- `djdevx/skills/` (`models.py`, `registry.py`, `installer.py`, `__init__.py`).
- Registered in `djdevx/main.py`.

## Part B — Generated-project scaffolding  (done)
- `ddx new` installs `zensical` (dev feature, PyPI), adds `docs`/`docs-build`/
  `test` pixi tasks, and installs all built-in skills.
- Templates: `AGENTS.md.j2`, `zensical.toml.j2`, `docs/` guide.

## Part D — Skills as installables  (this change)
Retire the bespoke `djdevx/skills/` registry/installer and make skills
first-class installables, so packages can pull in companion skills.

- **`Providers`**: move built-ins to `djdevx/providers/skills/` with
  `_base.py` (`BaseSkill`, `default_install`), `_registry.py`
  (`SKILL_REGISTRY`), and `__init__.py` (`domain_app` CLI +
  `install_all_builtin_skills`). Files ship via
  `templates/.agents/skills/<name>/`.
- **`SKILL` kind**: `InstallableKind("skill", Section.SKILLS)` added to
  `KIND_BY_SECTION`; `SKILL_KIND` in `provider.py`.
- **Companion `skills` field**: `InstallableConfig.skills: list[str]`
  (weak link — auto-install on add, no removal cascade, independently
  removable). e.g. `DjangoHtmxPackage.skills = ["htmx"]`; `HtmxSkill` has
  `default_install = False` so it is only installed as a companion.
- **Orchestrator**: `_auto_install(obj, verbose)` runs hard `needs` then
  weak companion `skills`; both short-circuit when empty.
- **CLI**: `domain_app` gains `require_project` → `ddx skill` requires a
  project. `djdevx/skills/` deleted; `main.py` / `new/__init__.py` rewired.
- **Tests**: `tests/skills/test_skills.py` rewritten (registry, self-contained
  guards, orchestrator add/remove, companion auto-install, CLI guard).
- **Docs**: `docs/developer-guide/skills-architecture.md` rewritten;
  `docs/developer-guide/code-standards.md`, `docs/user-guide/skills.md`,
  `docs/index.md`, `docs/cli/manual.md` updated.

## Part C — Skills independent of docs (done)

### C1. New built-in skill `code-standards`
`djdevx/skills/code-standards/`:
```
SKILL.md                 # standards body + Contents index (relative links)
project-structure.md
settings-and-config.md
urls.md
commands.md
testing.md
```
- Self-contained: relative links only, never `docs/`.
- Static (copytree, no Jinja): no `{{ python_version }}`; reference
  `pyproject.toml` instead.
- Content adapted from the generated `docs/developer-guide/` pages.

### C2. `AGENTS.md.j2`
- Skills are the agent source of truth (`code-standards`, `ddx`, `pixi`).
- Progressive-disclosure list points at `.agents/skills/`, not docs.
- Keep the `docs/developer-guide/` links under a "For humans" note.

### C3. Repo `.agents/skills/djdevx-standards/`
- Left unchanged (original docs-linking hub). It is developer tooling for this
  repo, not part of the target-project deliverable.

### C4. Repo docs
- `docs/user-guide/skills.md`: three built-ins, self-containment + progressive
  disclosure.
- `docs/developer-guide/skills-architecture.md`: flat layout, self-contained /
  progressive-disclosure rules, how to add a skill.
- `docs/developer-guide/code-standards.md`: skill bundle path.
- `docs/index.md`, `docs/user-guide/getting-started.md`: mention
  `code-standards`.

### C5. Tests
- `tests/skills/test_skills.py`: registry includes `code-standards`; guard that
  builtin skill links stay inside their skill dir, resolve, and never target
  `docs/`/`AGENTS.md`; flat-layout discovery.
- `tests/new/test_scaffold.py`: `code-standards` files land in the target
  project + `[skills.code-standards]` tracking.

## Verification
```
uv run pytest                      # full suite
uv run ruff check . && uv run ruff format --check .
uv run zensical build --clean      # repo docs (z-co)
# render templates -> zensical build in the scaffold
graphify update .
```

## Risks
- Duplication between the `code-standards` skill and the generated docs can
  drift (accepted; docs are human-facing).
- `TemplateManager` renders `{{ }}`/`{% %}` in `.j2` files only — the generated
  docs pages that need it (`code-standards.md.j2`) stay `.j2`; skill files are
  static.
- `zensical` is PyPI-only, so it stays in the `dev` feature only.
