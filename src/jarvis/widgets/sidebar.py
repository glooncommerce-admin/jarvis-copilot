"""Fixed left sidebar: logo, workspace navigation, user section.

UI_SPEC.md: the sidebar is for workspace organization, not page navigation,
and must always be visible.
"""

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QVBoxLayout, QWidget

from jarvis.ui.theme import SIDEBAR_WIDTH, Spacing
from jarvis.widgets.logo_mark import LogoMark
from jarvis.widgets.nav_item import NavItem
from jarvis.widgets.user_section import UserSection

_NAV_ENTRIES = (
    ("\U0001F4AC", "Conversations"),
    ("\U0001F4C1", "Recent Projects"),
    ("⭐", "Saved Analyses"),
    ("⚙", "Settings"),
)


class Sidebar(QWidget):
    """The permanent, fixed-width left navigation rail."""

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setObjectName("sidebar")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setFixedWidth(SIDEBAR_WIDTH)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(Spacing.SM, Spacing.SM, Spacing.SM, Spacing.SM)
        layout.setSpacing(Spacing.MD)

        layout.addWidget(LogoMark(self))

        nav_layout = QVBoxLayout()
        nav_layout.setContentsMargins(0, 0, 0, 0)
        nav_layout.setSpacing(4)
        for glyph, label in _NAV_ENTRIES:
            nav_layout.addWidget(NavItem(glyph, label, self))
        layout.addLayout(nav_layout)

        layout.addStretch()
        layout.addWidget(UserSection(self))
