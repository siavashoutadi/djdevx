"""Scaffold tests: the ``ddx new`` template tree and built-in skill install."""

import re
from pathlib import Path

from djdevx.providers.skills.bootstrap import install_all_builtin_skills
from djdevx.utils.templates.manager import TemplateManager

REPO_ROOT = Path(__file__).resolve().parents[2]
TEMPLATES = REPO_ROOT / "djdevx" / "new" / "templates"

_CONTEXT = {
    "project_name": "my-project",
    "project_description": "A generated project",
    "python_version": "3.14",
    "django_version": "6.0",
}


def _scaffold(dest: Path) -> None:
    TemplateManager().copy_templates(
        source_dir=TEMPLATES,
        dest_dir=dest,
        template_context=_CONTEXT,
        exclude_dirs=["__pycache__"],
    )


def test_scaffold_includes_agent_and_docs_files(tmp_path: Path) -> None:
    _scaffold(tmp_path)

    expected = [
        "AGENTS.md",
        "zensical.toml",
        "docs/index.md",
        "docs/developer-guide/index.md",
        "docs/developer-guide/project-structure.md",
        "docs/developer-guide/settings-and-config.md",
        "docs/developer-guide/urls.md",
        "docs/developer-guide/commands.md",
        "docs/developer-guide/testing.md",
        "docs/developer-guide/code-standards.md",
    ]
    for relative in expected:
        assert (tmp_path / relative).is_file(), relative


def test_agents_md_renders_project_name(tmp_path: Path) -> None:
    _scaffold(tmp_path)

    agents = (tmp_path / "AGENTS.md").read_text()
    assert "my-project" in agents
    assert ".agents/skills/" in agents


def test_zensical_nav_targets_exist(tmp_path: Path) -> None:
    _scaffold(tmp_path)

    zensical = (tmp_path / "zensical.toml").read_text()
    assert 'site_name = "my-project"' in zensical
    # Every nav target must be a real file in the docs tree.
    targets = re.findall(r'"([^"]+\.md)"', zensical)
    assert targets
    for target in targets:
        assert (tmp_path / "docs" / target).is_file(), target


def test_install_all_builtin_skills_into_scaffold(tmp_path: Path) -> None:
    _scaffold(tmp_path)

    install_all_builtin_skills(tmp_path)

    assert (tmp_path / ".agents" / "skills" / "ddx" / "SKILL.md").is_file()
    assert (tmp_path / ".agents" / "skills" / "pixi" / "SKILL.md").is_file()
    standards = tmp_path / ".agents" / "skills" / "code-standards"
    assert (standards / "SKILL.md").is_file()
    assert (standards / "project-structure.md").is_file()
    assert (standards / "settings-and-config.md").is_file()
    assert (standards / "urls.md").is_file()
    assert (standards / "commands.md").is_file()
    assert (standards / "testing.md").is_file()
    tracking = (tmp_path / "djdevx.toml").read_text()
    assert "[skills.ddx]" in tracking
    assert "[skills.pixi]" in tracking
    assert "[skills.code-standards]" in tracking
