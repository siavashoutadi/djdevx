import re

from djdevx.utils.types.pixi_types import PixiPackageSpec

from .._base import BasePackage
from .._registry import register

TAILWIND_LOAD_TAG = "tailwind_cli"
TAILWIND_CSS_TAG = "{% tailwind_css %}"
DARK_MODE_INCLUDE = "{% include './_tw_dark_mode.html' %}"

GITIGNORE_BLOCK = "\n# Tailwind\n/static/css/tailwind.min.css\n.django_tailwind_cli/\n"

COLLECTSTATIC_COMMAND = "pixi run --frozen manage.py collectstatic --noinput && \\"
TAILWIND_BUILD_COMMAND = "pixi run --frozen manage.py tailwind build --force && \\"


@register
class DjangoTailwindCliPackage(BasePackage):
    name: str = "django-tailwind-cli"
    display_name: str = "Django Tailwind CLI"
    pixi_packages: list[PixiPackageSpec] = [
        PixiPackageSpec("django-tailwind-cli<5", kind="pypi")
    ]

    def after_copy_templates(self, step=None) -> None:
        self.add_load_tags(TAILWIND_LOAD_TAG)
        self.add_head_snippet(TAILWIND_CSS_TAG, before="css/toasts.css")
        self.add_head_snippet(DARK_MODE_INCLUDE)
        self._update_gitignore()
        self._update_dockerfile()

    def before_pixi_remove(self, step=None) -> None:
        self.remove_load_tags(TAILWIND_LOAD_TAG)
        self.remove_head_snippet(TAILWIND_CSS_TAG)
        self.remove_head_snippet(DARK_MODE_INCLUDE)
        self._cleanup_gitignore()
        self._cleanup_dockerfile()

    def _update_gitignore(self) -> None:
        """Ignore the generated stylesheet and the downloaded CLI binary."""
        path = self.structure.gitignore_path
        if not path.exists():
            return
        content = path.read_text()
        if "/static/css/tailwind.min.css" in content:
            return
        content += GITIGNORE_BLOCK
        path.write_text(content)

    def _cleanup_gitignore(self) -> None:
        path = self.structure.gitignore_path
        if not path.exists():
            return
        content = path.read_text()
        if GITIGNORE_BLOCK not in content:
            return
        path.write_text(content.replace(GITIGNORE_BLOCK, ""))

    def _update_dockerfile(self) -> None:
        """Build Tailwind CSS before collectstatic runs in the Docker image."""
        path = self.structure.dockerfile_path
        if not path.exists():
            return
        content = path.read_text()
        if "manage.py tailwind build" in content:
            return
        content, replaced = re.subn(
            r"^([ \t]*)" + re.escape(COLLECTSTATIC_COMMAND) + r"$",
            lambda match: (
                f"{match.group(1)}{TAILWIND_BUILD_COMMAND}\n"
                f"{match.group(1)}{COLLECTSTATIC_COMMAND}"
            ),
            content,
            count=1,
            flags=re.MULTILINE,
        )
        if replaced:
            path.write_text(content)

    def _cleanup_dockerfile(self) -> None:
        path = self.structure.dockerfile_path
        if not path.exists():
            return
        content = path.read_text()
        content = re.sub(
            r"^[ \t]*" + re.escape(TAILWIND_BUILD_COMMAND) + r"\n",
            "",
            content,
            flags=re.MULTILINE,
        )
        path.write_text(content)
