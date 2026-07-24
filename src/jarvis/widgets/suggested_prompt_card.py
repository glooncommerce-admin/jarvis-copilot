"""Clickable chip offering a predefined prompt (PRODUCT_SPEC.md Quick Prompts)."""

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QPushButton


class SuggestedPromptCard(QPushButton):
    """A rounded card that, once wired to Claude, sends its prompt text."""

    def __init__(self, glyph: str, text: str, parent=None) -> None:
        super().__init__(f"{glyph}   {text}", parent)
        self.setObjectName("suggestedPromptCard")
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setMinimumHeight(48)
