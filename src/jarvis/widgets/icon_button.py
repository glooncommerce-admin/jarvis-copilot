"""Flat glyph button used for compact actions (attach, voice, send, ...)."""

from __future__ import annotations

from PySide6.QtCore import QSize, Qt
from PySide6.QtWidgets import QPushButton


class IconButton(QPushButton):
    """A borderless, square button that displays a single glyph.

    ``variant="primary"`` renders it as the accent-filled call-to-action
    (used for the send button); the default variant is a neutral, low
    emphasis control (used for attach/voice).
    """

    def __init__(
        self,
        glyph: str,
        tooltip: str = "",
        variant: str = "default",
        size: int = 40,
        parent=None,
    ) -> None:
        super().__init__(glyph, parent)
        self.setObjectName("iconButton")
        self.setProperty("variant", variant)
        self.setFixedSize(QSize(size, size))
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        if tooltip:
            self.setToolTip(tooltip)
