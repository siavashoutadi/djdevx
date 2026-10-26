"""Skill registry — SKILL_REGISTRY dict and register decorator."""

from ...installable.registry import Registry
from ...installable.models import SKILL
from ._base import BaseSkill

SKILL_REGISTRY: Registry[BaseSkill] = Registry(SKILL)
register = SKILL_REGISTRY.register
get_skill = SKILL_REGISTRY.get
list_skills = SKILL_REGISTRY.names
