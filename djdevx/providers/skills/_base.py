"""Base skill provider — the base class for all installable agent skills."""

from typing import ClassVar

from ...provider import SKILL_KIND, Provider


class BaseSkill(Provider):
    """Base class for installable AI agent skills.

    A skill's files live under ``templates/.agents/skills/<name>/`` and are
    copied into the project's agent skills directory by the standard
    scaffolding flow.

    ``default_install`` controls whether ``ddx new`` installs the skill for
    every project. Companion skills (auto-installed via another installable's
    ``skills`` field) set it to False.
    """

    kind = SKILL_KIND
    default_install: ClassVar[bool] = True
