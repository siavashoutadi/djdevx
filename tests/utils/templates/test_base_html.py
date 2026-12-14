"""Tests for djdevx.utils.templates.base_html.BaseHtml."""

from types import SimpleNamespace

import pytest

from djdevx.installable import Installable
from djdevx.utils.templates.base_html import BaseHtml

TEMPLATE = """{% load i18n static %}
<!DOCTYPE html>
<html lang="{{ LANGUAGE_CODE }}">
  <head>
    <meta charset="UTF-8">
    <title>Home</title>
    <link rel="stylesheet" href="{% static 'css/toasts.css' %}">
    {% block extra_head %}{% endblock %}
  </head>
  <body>
    {% block content %}
    {% endblock content %}
    <script src="{% static 'js/toasts.js' %}" defer></script>
  </body>
</html>
"""

INLINE_TEMPLATE = (
    "{% load static %}\n<html><head><title>Home</title></head><body></body></html>\n"
)

CSS_TAG = "{% tailwind_css %}"
DARK_INCLUDE = "{% include './_tw_dark_mode.html' %}"


def _write(tmp_path, content: str) -> BaseHtml:
    path = tmp_path / "_base.html"
    path.write_text(content)
    return BaseHtml(path)


def test_add_and_remove_head_snippet_round_trip(tmp_path):
    base = _write(tmp_path, TEMPLATE)

    base.add_head(CSS_TAG, before="css/toasts.css")
    base.add_head(DARK_INCLUDE)

    content = base.path.read_text()
    assert content.index(CSS_TAG) < content.index("css/toasts.css")
    assert content.index(DARK_INCLUDE) < content.index("</head>")

    base.remove_head(CSS_TAG)
    base.remove_head(DARK_INCLUDE)

    assert base.path.read_text() == TEMPLATE


def test_add_head_snippet_is_idempotent(tmp_path):
    base = _write(tmp_path, TEMPLATE)

    base.add_head(CSS_TAG)
    once = base.path.read_text()
    base.add_head(CSS_TAG)

    assert base.path.read_text() == once
    assert once.count(CSS_TAG) == 1


def test_add_head_snippet_uses_indentation_of_closing_tag(tmp_path):
    base = _write(tmp_path, TEMPLATE)

    base.add_head(CSS_TAG)

    assert f"    {CSS_TAG}\n  </head>" in base.path.read_text()


def test_add_head_snippet_falls_back_when_before_marker_missing(tmp_path):
    base = _write(tmp_path, TEMPLATE)

    base.add_head(CSS_TAG, before="does/not/exist.css")

    content = base.path.read_text()
    assert content.index(CSS_TAG) < content.index("</head>")


def test_add_head_snippet_handles_inline_head(tmp_path):
    base = _write(tmp_path, INLINE_TEMPLATE)

    base.add_head(CSS_TAG, before="css/toasts.css")
    base.add_head(DARK_INCLUDE)

    content = base.path.read_text()
    assert content.index(CSS_TAG) < content.index("</head>")
    assert content.index(DARK_INCLUDE) < content.index("</head>")
    assert content.count("</head>") == 1

    base.remove_head(CSS_TAG)
    base.remove_head(DARK_INCLUDE)

    assert base.path.read_text() == INLINE_TEMPLATE


def test_remove_head_snippet_is_order_independent(tmp_path):
    base = _write(tmp_path, INLINE_TEMPLATE)
    base.add_head(CSS_TAG)
    base.add_head(DARK_INCLUDE)

    base.remove_head(DARK_INCLUDE)
    base.remove_head(CSS_TAG)

    assert base.path.read_text() == INLINE_TEMPLATE


def test_add_head_snippet_does_not_move_snippet_outside_head(tmp_path):
    single_line = (
        '<html><head><title></title><link href="css/toasts.css"></head></html>'
    )
    base = _write(tmp_path, single_line)

    base.add_head(CSS_TAG, before="css/toasts.css")

    content = base.path.read_text()
    assert content.index("<head>") < content.index(CSS_TAG) < content.index("</head>")


def test_add_head_snippet_noops_without_head(tmp_path):
    content = "{% load static %}\n<html><body></body></html>\n"
    base = _write(tmp_path, content)

    base.add_head(CSS_TAG)

    assert base.path.read_text() == content


def test_add_and_remove_body_snippet_round_trip(tmp_path):
    base = _write(tmp_path, TEMPLATE)
    snippet = "<script src=\"{% static 'js/app.js' %}\"></script>"

    base.add_body(snippet)

    content = base.path.read_text()
    assert content.index(snippet) < content.index("</body>")

    base.remove_body(snippet)

    assert base.path.read_text() == TEMPLATE


def test_add_and_remove_body_snippet_handles_inline_body(tmp_path):
    content = "<html><head></head><body><p>Hi</p></body></html>"
    base = _write(tmp_path, content)
    snippet = "<script src=\"{% static 'js/app.js' %}\"></script>"

    base.add_body(snippet)

    updated = base.path.read_text()
    assert updated.index("<body>") < updated.index(snippet) < updated.index("</body>")

    base.remove_body(snippet)

    assert base.path.read_text() == content


def test_add_load_tags_merges_space_separated(tmp_path):
    base = _write(tmp_path, TEMPLATE)

    base.add_load_tags("tailwind_cli")

    assert "{% load i18n static tailwind_cli %}" in base.path.read_text()
    assert base.path.read_text().count("{% load") == 1

    base.remove_load_tags("tailwind_cli")

    assert base.path.read_text() == TEMPLATE


def test_tag_builders():
    assert (
        BaseHtml.stylesheet_tag("css/vendor/app.css")
        == '<link rel="stylesheet" href="{% static \'css/vendor/app.css\' %}">'
    )
    assert BaseHtml.script_tag("js/vendor/app.js") == (
        "<script src=\"{% static 'js/vendor/app.js' %}\"></script>"
    )
    assert BaseHtml.script_tag("js/vendor/app.js", module=True) == (
        '<script type="module" src="{% static \'js/vendor/app.js\' %}"></script>'
    )


class TestInstallableHelpers:
    def _installable(self, tmp_path) -> tuple[Installable, object]:
        path = tmp_path / "_base.html"
        path.write_text(TEMPLATE)
        installable = Installable(name="test")
        installable._structure = SimpleNamespace(base_template=path)
        return installable, path

    def test_add_script_defaults_to_head(self, tmp_path):
        installable, path = self._installable(tmp_path)

        installable.add_script("js/app.js")

        content = path.read_text()
        assert "<script src=\"{% static 'js/app.js' %}\"></script>" in content
        assert content.index("js/app.js") < content.index("</head>")

        installable.remove_script("js/app.js")

        assert path.read_text() == TEMPLATE

    def test_add_script_can_target_body(self, tmp_path):
        installable, path = self._installable(tmp_path)

        installable.add_script("js/app.js", location="body")

        content = path.read_text()
        assert content.index("js/app.js") < content.index("</body>")
        assert content.index("js/app.js") > content.index("</head>")

        installable.remove_script("js/app.js", location="body")

        assert path.read_text() == TEMPLATE

    def test_add_stylesheet(self, tmp_path):
        installable, path = self._installable(tmp_path)

        installable.add_stylesheet("css/app.css")

        assert "href=\"{% static 'css/app.css' %}\"" in path.read_text()

        installable.remove_stylesheet("css/app.css")

        assert path.read_text() == TEMPLATE

    def test_add_script_rejects_unknown_location(self, tmp_path):
        installable, _ = self._installable(tmp_path)

        with pytest.raises(ValueError, match="Unknown script location"):
            installable.add_script("js/app.js", location="footer")
