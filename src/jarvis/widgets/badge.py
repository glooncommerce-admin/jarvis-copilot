"""Small pill-shaped indicator used for status and model labels."""

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHBoxLayout, QWidget

from jarvis.ui.theme import Spacing
from jarvis.widgets.label import Label


class Badge(QWidget):
    """A rounded pill containing text, with an optional leading status dot.

    Used in the header for the AI status ("Ready") and the model badge
    ("Claude Sonnet 5").
    """

    def __init__(self, text: str, status: str | None = None, parent=None) -> None:
        super().__init__(parent)
        self.setObjectName("badge")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(Spacing.XS + 2, 4, Spacing.XS + 2, 4)
        layout.setSpacing(6)

        if status is not None:
            dot = QWidget(self)
            dot.setObjectName("statusDot")
            dot.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
            dot.setProperty("status", status)
            dot.setFixedSize(8, 8)
            layout.addWidget(dot)

        label = Label(text, role="caption")
        layout.addWidget(label)
