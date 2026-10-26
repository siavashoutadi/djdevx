"""ddx skill — how to use the ddx CLI in a djdevx project."""

from .._base import BaseSkill
from .._registry import register


@register
class DdxSkill(BaseSkill):
    name: str = "ddx"
    display_name: str = "Using ddx"
    description: str = (
        "How to use the ddx (djdevx) CLI inside this project. Use when "
        "installing or removing Django packages, features, frameworks, "
        "databases, caches, task queues or schedulers; creating Django apps; "
        "or managing settings and secrets."
    )
