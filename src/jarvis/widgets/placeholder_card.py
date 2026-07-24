"""Inactive preview of an AI response block type (UI_SPEC.md AI Response System).

Shows only the capability's name, never fabricated business data
(CLAUDE.md: never fabricate sample business data).
"""

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QVBoxLayout, QWidget

from jarvis.ui.theme import Spacing
from jarvis.widgets.label import Label


class PlaceholderCard(QWidget):
    """A dashed, inactive card naming a response type available after upload."""

    def __init__(self, glyph: str, title: str, parent=None) -> None:
        super().__init__(parent)
        self.setObjectName("placeholderCard")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setMinimumHeight(96)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(Spacing.SM, Spacing.SM, Spacing.SM, Spacing.SM)
        layout.setSpacing(6)

        layout.addWidget(Label(glyph, role="h2"))
        layout.addWidget(Label(title, role="body"))
        layout.addWidget(Label("Available after upload", role="caption", muted=True))
        layout.addStretch()
