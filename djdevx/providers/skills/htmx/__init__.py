"""htmx skill — using django-htmx in a djdevx project."""

from .._base import BaseSkill
from .._registry import register


@register
class HtmxSkill(BaseSkill):
    name: str = "htmx"
    display_name: str = "Using htmx"
    default_install = False
    description: str = (
        "How to build interactive pages with htmx and django-htmx in this "
        "project: hx-* attributes, CSRF handling, partial views, response "
        "helpers, and out-of-band swaps."
    )
