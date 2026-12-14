import os
import re
from pathlib import Path

from typer.testing import CliRunner

from djdevx.core.process import PixiRunner
from djdevx.main import app
from tests.test_helpers import create_test_django_project

runner = CliRunner()
DATA_DIR = Path(__file__).parent / "data" / "django_tailwind_cli"

TAILWIND_CSS_TAG = "{% tailwind_css %}"
DARK_MODE_INCLUDE = "{% include './_tw_dark_mode.html' %}"
TAILWIND_BUILD_COMMAND = "pixi run --frozen manage.py tailwind build --force"
COLLECTSTATIC_COMMAND = "pixi run --frozen manage.py collectstatic --noinput"


def _load_tag_present(content: str, tag: str) -> bool:
    return (
        re.search(rf"\{{%\s*load\s+[^%]*\b{re.escape(tag)}\b[^%]*%\}}", content)
        is not None
    )


def test_django_tailwind_cli_install_and_remove(temp_dir):
    """
    Test django-tailwind-cli package installation and removal.
    """

    create_test_django_project(temp_dir, runner)

    os.chdir(temp_dir)

    settings_file = temp_dir / "settings" / "packages" / "django_tailwind_cli.py"
    dark_mode_template = temp_dir / "templates" / "_tw_dark_mode.html"
    input_css = temp_dir / "tailwind" / "src" / "css" / "input.css"
    base_template = temp_dir / "templates" / "_base.html"
    gitignore = temp_dir / ".gitignore"
    dockerfile = temp_dir / "Dockerfile"

    # Simulate another provider (e.g. django-htmx) adding attributes to <body>
    # before this package is installed.
    base_template.write_text(
        base_template.read_text().replace("<body>", "<body hx-headers='{}'>", 1)
    )

    original_base_template = base_template.read_text()
    original_gitignore = gitignore.read_text()
    original_dockerfile = dockerfile.read_text()

    result = runner.invoke(
        app,
        [
            "packages",
            "add",
            "django_tailwind_cli",
        ],
    )

    assert result.exit_code == 0, f"Install failed: {result.output}"

    assert settings_file.exists(), "Settings file not created"

    expected_settings_file = (
        DATA_DIR / "settings" / "packages" / "django_tailwind_cli.py"
    )
    expected_content = expected_settings_file.read_text()
    actual_content = settings_file.read_text()
    assert actual_content == expected_content, "Settings content mismatch"

    assert dark_mode_template.exists(), "Dark mode template not created"

    expected_dark_mode = DATA_DIR / "templates" / "_tw_dark_mode.html"
    expected_content = expected_dark_mode.read_text()
    actual_content = dark_mode_template.read_text()
    assert actual_content == expected_content, "Dark mode template content mismatch"

    assert input_css.exists(), "input.css not created"

    expected_input_css = DATA_DIR / "tailwind" / "src" / "css" / "input.css"
    expected_content = expected_input_css.read_text()
    actual_content = input_css.read_text()
    assert actual_content == expected_content, "input.css content mismatch"

    assert base_template.exists(), "Base template not found"

    template_content = base_template.read_text()
    head_close = template_content.index("</head>")

    assert _load_tag_present(template_content, "tailwind_cli"), (
        "tailwind_cli load tag not added to base template"
    )
    assert TAILWIND_CSS_TAG in template_content, (
        "Tailwind CSS tag not added to base template"
    )
    assert DARK_MODE_INCLUDE in template_content, (
        "Dark mode include not added to base template"
    )
    assert template_content.index(TAILWIND_CSS_TAG) < head_close, (
        "Tailwind CSS tag was not added inside <head>"
    )
    assert template_content.index(DARK_MODE_INCLUDE) < head_close, (
        "Dark mode include was not added inside <head>"
    )
    assert template_content.index(TAILWIND_CSS_TAG) < template_content.index(
        "css/toasts.css"
    ), "Tailwind CSS should load before the project stylesheet"

    gitignore_content = gitignore.read_text()
    assert "/static/css/tailwind.min.css" in gitignore_content, (
        "tailwind output not added to .gitignore"
    )
    assert ".django_tailwind_cli/" in gitignore_content, (
        "tailwind CLI binary directory not added to .gitignore"
    )
    assert "node_modules/" not in gitignore_content, (
        "node_modules should not be ignored for django-tailwind-cli"
    )

    dockerfile_content = dockerfile.read_text()
    assert TAILWIND_BUILD_COMMAND in dockerfile_content, (
        "tailwind build command not added to Dockerfile"
    )
    assert dockerfile_content.index(TAILWIND_BUILD_COMMAND) < dockerfile_content.index(
        COLLECTSTATIC_COMMAND
    ), "tailwind build must run before collectstatic"

    assert PixiRunner().has_dependency("django-tailwind-cli"), (
        "django-tailwind-cli dependency not found after installation"
    )

    os.chdir(temp_dir)
    result = runner.invoke(
        app,
        [
            "packages",
            "remove",
            "django_tailwind_cli",
        ],
    )

    assert result.exit_code == 0, f"Remove failed: {result.output}"

    assert not settings_file.exists(), "Settings file not removed"
    assert not dark_mode_template.exists(), "Dark mode template not removed"
    assert not input_css.exists(), "input.css not removed"

    assert base_template.read_text() == original_base_template, (
        "Base template was not restored after removal"
    )
    assert gitignore.read_text() == original_gitignore, (
        ".gitignore was not restored after removal"
    )
    assert dockerfile.read_text() == original_dockerfile, (
        "Dockerfile was not restored after removal"
    )

    assert not PixiRunner().has_dependency("django-tailwind-cli"), (
        "django-tailwind-cli dependency found after removal"
    )


def test_django_tailwind_cli_handles_inline_head_and_gitignore_without_newline(
    temp_dir,
):
    """Tailwind snippets must not corrupt an inline ``</head>`` and removal must
    restore a ``.gitignore`` that does not end with a newline byte-for-byte."""

    create_test_django_project(temp_dir, runner)
    os.chdir(temp_dir)

    base_template = temp_dir / "templates" / "_base.html"
    gitignore = temp_dir / ".gitignore"

    # Collapse the head onto a single line so ``</head>`` shares its line with
    # other markup, and drop the trailing newline from ``.gitignore``.
    base_template.write_text(
        re.sub(r"\s*</head>", "</head>", base_template.read_text(), count=1)
    )
    gitignore.write_text(gitignore.read_text().rstrip("\n"))

    original_base_template = base_template.read_text()
    original_gitignore = gitignore.read_text()
    assert not original_gitignore.endswith("\n")

    result = runner.invoke(app, ["packages", "add", "django_tailwind_cli"])

    assert result.exit_code == 0, f"Install failed: {result.output}"

    template_content = base_template.read_text()
    head_close = template_content.index("</head>")

    assert template_content.count("</head>") == 1, "Inline </head> was corrupted"
    assert TAILWIND_CSS_TAG in template_content
    assert DARK_MODE_INCLUDE in template_content
    assert template_content.index(TAILWIND_CSS_TAG) < head_close
    assert template_content.index(DARK_MODE_INCLUDE) < head_close

    assert gitignore.read_text().startswith(original_gitignore), (
        ".gitignore was unexpectedly rewritten before the Tailwind block"
    )

    result = runner.invoke(app, ["packages", "remove", "django_tailwind_cli"])

    assert result.exit_code == 0, f"Remove failed: {result.output}"

    assert base_template.read_text() == original_base_template, (
        "Base template was not restored after removal"
    )
    assert gitignore.read_text() == original_gitignore, (
        ".gitignore was not restored byte-for-byte after removal"
    )
