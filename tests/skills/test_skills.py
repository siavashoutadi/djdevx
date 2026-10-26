"""Tests for agent skills as installables (registry, orchestrator, CLI)."""

import re
from pathlib import Path

import pytest
from typer.testing import CliRunner

from djdevx.providers.skills import app
from djdevx.providers.skills._base import BaseSkill
from djdevx.providers.skills._registry import SKILL_REGISTRY, get_skill
from djdevx.installable.orchestrator import (
    _auto_install_skills,
    _find_dependents,
    add_installable,
    remove_installable,
)
from djdevx.utils.tracking import ProjectTracking, Section

REPO_SKILLS = Path(__file__).resolve().parents[2] / "djdevx" / "providers" / "skills"

_MD_LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
_EXTERNAL_PREFIXES = ("http://", "https://", "mailto:", "#")


def _make_project(tmp_path: Path) -> Path:
    (tmp_path / "djdevx.toml").write_text('project_name = "t"\n')
    return tmp_path


def _relative_links(text: str) -> list[str]:
    targets = []
    for match in _MD_LINK.findall(text):
        target = match.split(" ", 1)[0].strip("<>")
        if target.startswith(_EXTERNAL_PREFIXES):
            continue
        targets.append(target.split("#", 1)[0])
    return [t for t in targets if t]


@pytest.fixture
def project(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    root = _make_project(tmp_path)
    monkeypatch.chdir(root)
    monkeypatch.setattr(
        "djdevx.installable.lifecycle.format_files", lambda *a, **k: None
    )
    return root


def _skill_template_root(provider_dir: Path) -> Path:
    return provider_dir / "templates" / ".agents" / "skills" / provider_dir.name


# ── Registry ───────────────────────────────────────────────────────────────────


class TestRegistry:
    def test_discovers_builtin_skills(self) -> None:
        assert {"ddx", "pixi", "code-standards", "htmx"} <= set(SKILL_REGISTRY.names())

    def test_skills_are_skill_kind(self) -> None:
        assert BaseSkill.kind.name == "skill"
        for cls in SKILL_REGISTRY.values():
            assert cls.kind.name == "skill"

    def test_each_skill_has_metadata_and_templates(self) -> None:
        for name in SKILL_REGISTRY.names():
            cls = SKILL_REGISTRY.get(name)
            assert cls.model_fields["display_name"].default, name
            assert cls.model_fields["description"].default, name
            provider_dir = REPO_SKILLS / name
            assert (_skill_template_root(provider_dir) / "SKILL.md").is_file(), name

    def test_get_skill_normalizes_and_raises(self) -> None:
        assert get_skill("ddx")().name == "ddx"
        with pytest.raises(KeyError):
            get_skill("does-not-exist")


class TestSelfContained:
    def _template_roots(self) -> list[Path]:
        return [
            _skill_template_root(p)
            for p in sorted(REPO_SKILLS.iterdir())
            if p.is_dir() and (_skill_template_root(p) / "SKILL.md").is_file()
        ]

    def test_builtin_skill_templates_exist(self) -> None:
        assert self._template_roots()

    def test_links_stay_within_their_skill_and_resolve(self) -> None:
        for root in self._template_roots():
            for md_file in root.rglob("*.md"):
                for target in _relative_links(md_file.read_text(encoding="utf-8")):
                    resolved = (md_file.parent / target).resolve()
                    assert root.resolve() in resolved.parents, (
                        f"{md_file.relative_to(root)} escapes its skill dir: {target}"
                    )
                    assert resolved.is_file(), (
                        f"broken link {target!r} in {md_file.relative_to(root)}"
                    )

    def test_skills_do_not_link_to_project_docs_or_agents_md(self) -> None:
        for root in self._template_roots():
            for md_file in root.rglob("*.md"):
                for target in _relative_links(md_file.read_text(encoding="utf-8")):
                    assert "docs/" not in target, f"{root.name}: {target}"
                    assert Path(target).name != "AGENTS.md", root.name


# ── Install / remove via the orchestrator ──────────────────────────────────────


class TestInstall:
    def test_add_copies_files_and_tracks(self, project: Path) -> None:
        assert add_installable(get_skill("ddx"), "ddx") is True

        assert (project / ".agents" / "skills" / "ddx" / "SKILL.md").is_file()
        assert ProjectTracking(project).is_installed(Section.SKILLS, "ddx")

    def test_install_is_idempotent(self, project: Path) -> None:
        assert add_installable(get_skill("ddx"), "ddx") is True
        assert add_installable(get_skill("ddx"), "ddx") is False

    def test_remove_deletes_dir_and_tracking(self, project: Path) -> None:
        add_installable(get_skill("ddx"), "ddx")

        assert remove_installable(get_skill("ddx"), "ddx") is True
        assert not ProjectTracking(project).is_installed(Section.SKILLS, "ddx")
        assert not (project / ".agents" / "skills" / "ddx").exists()


# ── Companion skills (weak link) ───────────────────────────────────────────────


class TestCompanionSkills:
    def test_auto_install_skills_installs_named_skill(self, project: Path) -> None:
        _auto_install_skills(["ddx"], verbose=False)

        assert (project / ".agents" / "skills" / "ddx" / "SKILL.md").is_file()
        assert ProjectTracking(project).is_installed(Section.SKILLS, "ddx")

    def test_auto_install_skills_skips_unknown(self, project: Path) -> None:
        _auto_install_skills(["does-not-exist"], verbose=False)
        assert not ProjectTracking(project).is_installed(
            Section.SKILLS, "does-not-exist"
        )

    def test_skills_field_is_a_weak_link(self, project: Path) -> None:
        from djdevx.providers.packages.django_htmx import DjangoHtmxPackage

        pkg = DjangoHtmxPackage()
        assert pkg.skills == ["htmx"]
        assert pkg.needs == []

        ProjectTracking(project).add(Section.PACKAGES, "django-htmx", pkg.display_name)
        assert _find_dependents(get_skill("htmx")) == []


# ── Companion field normalisation ──────────────────────────────────────────────


class TestSkillsField:
    def test_skill_names_are_normalized(self) -> None:
        from djdevx.providers.packages.django_htmx import DjangoHtmxPackage

        pkg = DjangoHtmxPackage(skills=["code_standards"])
        assert pkg.skills == ["code-standards"]

    def test_field_defaults_empty(self) -> None:
        assert get_skill("ddx")().skills == []


# ── CLI ────────────────────────────────────────────────────────────────────────


class TestCli:
    def _invoke(self, args: list[str], root: Path, monkeypatch: pytest.MonkeyPatch):
        monkeypatch.chdir(root)
        return CliRunner().invoke(app, args)

    def test_list_shows_skills(self, tmp_path, monkeypatch) -> None:
        root = _make_project(tmp_path)
        result = self._invoke(["list"], root, monkeypatch)

        assert result.exit_code == 0
        assert "ddx" in result.output
        assert "pixi" in result.output

    def test_add_specific_skill(self, tmp_path, monkeypatch) -> None:
        root = _make_project(tmp_path)
        monkeypatch.setattr(
            "djdevx.installable.lifecycle.format_files", lambda *a, **k: None
        )
        result = self._invoke(["add", "ddx"], root, monkeypatch)

        assert result.exit_code == 0
        assert ProjectTracking(root).is_installed(Section.SKILLS, "ddx")

    def test_add_unknown_skill_fails(self, tmp_path, monkeypatch) -> None:
        root = _make_project(tmp_path)
        result = self._invoke(["add", "nope"], root, monkeypatch)

        assert result.exit_code == 1

    def test_remove_specific_skill(self, tmp_path, monkeypatch) -> None:
        root = _make_project(tmp_path)
        monkeypatch.chdir(root)
        monkeypatch.setattr(
            "djdevx.installable.lifecycle.format_files", lambda *a, **k: None
        )
        add_installable(get_skill("ddx"), "ddx")

        result = self._invoke(["remove", "ddx"], root, monkeypatch)

        assert result.exit_code == 0
        assert not ProjectTracking(root).is_installed(Section.SKILLS, "ddx")

    def test_outside_project_fails(self, tmp_path, monkeypatch) -> None:
        empty = tmp_path / "empty"
        empty.mkdir()
        result = self._invoke(["list"], empty, monkeypatch)

        assert result.exit_code == 1


class TestBootstrap:
    def test_default_skill_names_excludes_companions(self) -> None:
        from djdevx.providers.skills.bootstrap import default_skill_names

        names = default_skill_names()
        assert "ddx" in names
        assert "pixi" in names
        assert "code-standards" in names
        assert "htmx" not in names

    def test_install_all_builtin_skills_installs_defaults_only(
        self, project: Path
    ) -> None:
        from djdevx.providers.skills.bootstrap import install_all_builtin_skills

        install_all_builtin_skills(project)

        assert ProjectTracking(project).is_installed(Section.SKILLS, "ddx")
        assert ProjectTracking(project).is_installed(Section.SKILLS, "pixi")
        assert ProjectTracking(project).is_installed(Section.SKILLS, "code-standards")
        assert not ProjectTracking(project).is_installed(Section.SKILLS, "htmx")

    def test_install_all_builtin_skills_restores_cwd_on_failure(
        self, project: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        from djdevx.providers.skills import bootstrap

        before = Path.cwd()
        monkeypatch.setattr(
            bootstrap,
            "default_skill_names",
            lambda: (_ for _ in ()).throw(RuntimeError("boom")),
        )

        with pytest.raises(RuntimeError, match="boom"):
            bootstrap.install_all_builtin_skills(project)

        assert Path.cwd() == before
