"""Helpers for idempotently editing the project's ``_base.html`` template."""

from __future__ import annotations

import re
from pathlib import Path

from .load_tags import LoadTagManager

HEAD_CLOSE = "</head>"
BODY_CLOSE = "</body>"


class BaseHtml:
    """Add/remove load tags and snippets in the project's base template.

    Every mutation is idempotent and reversible: adding a snippet and then
    removing it restores the original file byte-for-byte for the generated
    scaffold, and removal never deletes surrounding markup such as ``</head>``.
    """

    def __init__(self, path: Path):
        self.path = path

    # ------------------------------------------------------------------
    # Load tags
    # ------------------------------------------------------------------

    def add_load_tags(self, *tags: str) -> None:
        """Merge ``tags`` into the template's ``{% load %}`` statement.

        The tags are appended space-separated to the first ``{% load %}``
        statement (keeping the canonical alphabetical order) or a new
        statement is prepended when none exists.
        """
        content = self._read()
        if content is None:
            return
        for tag in tags:
            content = LoadTagManager.add_load_tag(content, tag)
        self._write(content)

    def remove_load_tags(self, *tags: str) -> None:
        """Remove ``tags`` from the template's ``{% load %}`` statement."""
        content = self._read()
        if content is None:
            return
        for tag in tags:
            content = LoadTagManager.remove_load_tag(content, tag)
        self._write(content)

    # ------------------------------------------------------------------
    # Snippets
    # ------------------------------------------------------------------

    def add_head(self, snippet: str, *, before: str | None = None) -> None:
        """Insert ``snippet`` inside ``<head>``.

        When ``before`` is given, the snippet is inserted before the line
        containing that marker (falling back to ``</head>`` when the marker is
        missing). Otherwise it is inserted immediately before ``</head>``.
        """
        self._add_snippet(HEAD_CLOSE, snippet, before=before)

    def remove_head(self, snippet: str) -> None:
        """Remove a snippet previously added with :meth:`add_head`."""
        self._remove_snippet(snippet)

    def add_body(self, snippet: str) -> None:
        """Insert ``snippet`` inside ``<body>``, immediately before ``</body>``."""
        self._add_snippet(BODY_CLOSE, snippet)

    def remove_body(self, snippet: str) -> None:
        """Remove a snippet previously added with :meth:`add_body`."""
        self._remove_snippet(snippet)

    # ------------------------------------------------------------------
    # Tag builders
    # ------------------------------------------------------------------

    @staticmethod
    def stylesheet_tag(href: str) -> str:
        """Build a ``<link>`` tag for a project-relative static path."""
        return f'<link rel="stylesheet" href="{{% static \'{href}\' %}}">'

    @staticmethod
    def script_tag(src: str, *, module: bool = False) -> str:
        """Build a ``<script>`` tag for a project-relative static path."""
        module_attr = ' type="module"' if module else ""
        return f"<script{module_attr} src=\"{{% static '{src}' %}}\"></script>"

    # ------------------------------------------------------------------
    # Internals
    # ------------------------------------------------------------------

    def _read(self) -> str | None:
        if not self.path.exists():
            return None
        return self.path.read_text()

    def _write(self, content: str) -> None:
        self.path.write_text(content)

    def _add_snippet(
        self, closing_tag: str, snippet: str, *, before: str | None = None
    ) -> None:
        content = self._read()
        if content is None or snippet in content:
            return

        updated = content
        if before is not None:
            updated = self._insert_before_line(content, snippet, before)
        if updated == content:
            updated = self._insert_before_closing(content, snippet, closing_tag)

        if updated != content:
            self._write(updated)

    def _remove_snippet(self, snippet: str) -> None:
        content = self._read()
        if content is None:
            return
        updated = self._strip_snippet(content, snippet)
        if updated != content:
            self._write(updated)

    @classmethod
    def _content_indent(cls, content: str, line_start: int, closing_indent: str) -> str:
        """Match siblings' indentation when they are deeper than the closer."""
        position = line_start
        while position > 0:
            prev_start = content.rfind("\n", 0, position - 1) + 1
            prev_line = content[prev_start:position].rstrip("\r\n")
            if prev_line.strip():
                prev_indent = re.match(r"[ \t]*", prev_line).group(0)
                if len(prev_indent) > len(closing_indent):
                    return prev_indent
                break
            position = prev_start
        return closing_indent

    @classmethod
    def _insert_before_closing(
        cls, content: str, snippet: str, closing_tag: str
    ) -> str:
        index = content.find(closing_tag)
        if index == -1:
            return content

        line_start = content.rfind("\n", 0, index) + 1
        prefix = content[line_start:index]
        if prefix.strip() == "":
            # The closing tag is alone on its line: insert a new line above it.
            indent = cls._content_indent(content, line_start, prefix)
            return content[:line_start] + f"{indent}{snippet}\n" + content[line_start:]

        # The closing tag shares its line with other markup. Insert inline so
        # the snippet still lands inside the element and removal is exact.
        return content[:index] + snippet + content[index:]

    @staticmethod
    def _insert_before_line(content: str, snippet: str, marker: str) -> str:
        index = content.find(marker)
        if index == -1:
            return content

        head_start = content.find("<head")
        same_line_as_head = head_start != -1 and content.rfind(
            "\n", 0, head_start
        ) == content.rfind("\n", 0, index)
        if same_line_as_head:
            # Inserting before this line would place the snippet outside
            # <head>; let the caller fall back to the closing tag.
            return content

        line_start = content.rfind("\n", 0, index) + 1
        indent = re.match(r"[ \t]*", content[line_start:]).group(0)
        return content[:line_start] + f"{indent}{snippet}\n" + content[line_start:]

    @staticmethod
    def _strip_snippet(content: str, snippet: str) -> str:
        escaped = re.escape(snippet)

        # Preferred: the snippet occupies its own (possibly indented) line.
        standalone = re.sub(
            rf"^[ \t]*{escaped}[ \t]*(?:\r?\n|$)",
            "",
            content,
            count=1,
            flags=re.MULTILINE,
        )
        if standalone != content:
            return standalone

        # Fallback: inline insertion placed the snippet on a shared line.
        for candidate in (f"\n{snippet}\n", f"\n{snippet}", f"{snippet}\n", snippet):
            if candidate in content:
                return content.replace(candidate, "", 1)
        return content
