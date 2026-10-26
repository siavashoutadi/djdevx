"""Bootstrap helpers for built-in agent skills."""

import contextlib
from pathlib import Path

from ...core.console import NestedStep
from ...core.discovery import discover_and_register
from ...installable.orchestrator import add_installable
from . import __name__ as _package_name
from . import __path__ as _package_path
from ._registry import SKILL_REGISTRY


def _ensure_registered() -> None:
    discover_and_register(_package_path, _package_name)


def default_skill_names() -> list[str]:
    """Return built-in skills installed by default for new projects."""
    _ensure_registered()
    return [
        name
        for name in SKILL_REGISTRY.names()
        if SKILL_REGISTRY.get(name).default_install
    ]


def install_all_builtin_skills(
    project_root: Path, *, step: NestedStep | None = None
) -> None:
    """Install default built-in skills into an existing project root.

    Companion skills (``default_install = False``) are skipped; they are
    pulled in on demand via another installable's ``skills`` field.
    """
    with contextlib.chdir(project_root):
        for name in default_skill_names():
            add_installable(SKILL_REGISTRY.get(name), name)
    if step:
        step.ok("Built-in agent skills installed.")
