import re

from .._base import BasePackage
from djdevx.utils.types.pixi_types import PixiPackageSpec
from .._registry import register

HTMX_LOAD_TAG = "django_htmx"
HTMX_SCRIPT = "{% htmx_script %}"
HTMX_BODY_ATTR = """hx-headers='{"X-CSRFToken": "{{ csrf_token }}"}'"""


@register
class DjangoHtmxPackage(BasePackage):
    name: str = "django-htmx"
    display_name: str = "Django HTMX"
    pixi_packages: list[PixiPackageSpec] = [PixiPackageSpec("django-htmx")]
    skills: list[str] = ["htmx"]

    def after_copy_templates(self, step=None) -> None:
        self.add_load_tags(HTMX_LOAD_TAG)
        self.add_head_snippet(HTMX_SCRIPT, before="{% block extra_head %}")
        self._add_hx_headers()

    def before_pixi_remove(self, step=None) -> None:
        self.remove_head_snippet(HTMX_SCRIPT)
        self.remove_load_tags(HTMX_LOAD_TAG)
        self._remove_hx_headers()

    def _add_hx_headers(self) -> None:
        path = self.structure.base_template
        if not path.exists():
            return
        content = path.read_text()
        if "hx-headers=" in content:
            return

        updated = re.sub(
            r"(<body\b[^>]*)(>)",
            lambda match: f"{match.group(1)} {HTMX_BODY_ATTR}{match.group(2)}",
            content,
            count=1,
        )
        if updated != content:
            path.write_text(updated)

    def _remove_hx_headers(self) -> None:
        path = self.structure.base_template
        if not path.exists():
            return
        content = path.read_text()
        updated = re.sub(
            r"""\s+hx-headers=['"]\{"X-CSRFToken": "\{\{ csrf_token \}\}"\}['"]""",
            "",
            content,
            count=1,
        )
        if updated != content:
            path.write_text(updated)

    # Backward-compatible aliases for existing tests/callers.
    def _add_htmx_snippets(self) -> None:
        self.after_copy_templates()

    def _remove_htmx_snippets(self) -> None:
        self.before_pixi_remove()
