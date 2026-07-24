"""JARVIS wordmark glyph shown at the top of the sidebar."""

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHBoxLayout, QWidget

from jarvis.widgets.label import Label


class LogoMark(QWidget):
    """A rounded accent square with a "J" glyph, plus the product name."""

    def __init__(self, parent=None) -> None:
        super().__init__(parent)

        mark = QWidget(self)
        mark.setObjectName("logoMark")
        mark.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        mark.setFixedSize(32, 32)
        mark_layout = QHBoxLayout(mark)
        mark_layout.setContentsMargins(0, 0, 0, 0)
        glyph = Label("J", role="h3")
        glyph.setObjectName("logoGlyph")
        glyph.setAlignment(Qt.AlignmentFlag.AlignCenter)
        mark_layout.addWidget(glyph)

        name = Label("JARVIS", role="h3")

        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)
        layout.addWidget(mark)
        layout.addWidget(name)
        layout.addStretch()
