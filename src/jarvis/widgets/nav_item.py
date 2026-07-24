"""A single sidebar navigation entry.

JARVIS has no page navigation (UI_SPEC.md: the sidebar organizes the
workspace, it does not switch screens), so nav items are visual placeholders
for workspace organization features that are not yet implemented.
"""

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QPushButton


class NavItem(QPushButton):
    """A flat, left-aligned button with a leading glyph and a label."""

    def __init__(self, glyph: str, label: str, parent=None) -> None:
        super().__init__(f"{glyph}   {label}", parent)
        self.setObjectName("navItem")
        self.setCursor(Qt.CursorShape.PointingHandCursor)
