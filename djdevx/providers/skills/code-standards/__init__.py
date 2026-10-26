"""code-standards skill — project-wide code standards and developer guide."""

from .._base import BaseSkill
from .._registry import register


@register
class CodeStandardsSkill(BaseSkill):
    name: str = "code-standards"
    display_name: str = "Project Standards"
    description: str = (
        "Project-wide code standards, conventions, and a self-contained "
        "developer guide for this Django project. Use as the reference for "
        "coding style, tooling, Django patterns, settings and secrets, URLs, "
        "commands, and testing."
    )
