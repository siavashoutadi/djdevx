"""Skills CLI — install AI agent skills into the current project."""

from ...cli.factory import domain_app
from ._base import BaseSkill
from ._registry import SKILL_REGISTRY

app = domain_app(
    BaseSkill,
    label="Skill",
    registry=SKILL_REGISTRY,
    discover_path=__path__,
    discover_name=__name__,
    supports_multi=True,
    require_project=True,
)
