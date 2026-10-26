"""pixi skill — how to use pixi in a djdevx project."""

from .._base import BaseSkill
from .._registry import register


@register
class PixiSkill(BaseSkill):
    name: str = "pixi"
    display_name: str = "Using pixi"
    description: str = (
        "How to use pixi in this project: running tasks and Django management "
        "commands, adding and removing dependencies, working with the dev/prod "
        "environments, and updating or upgrading packages."
    )
