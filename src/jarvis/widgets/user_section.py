"""User area pinned to the bottom of the sidebar.

JARVIS has no authentication or accounts in the current MVP scope
(PRODUCT_SPEC.md Non-Goals), so this reflects the local, session-only state
truthfully rather than implying a signed-in identity.
"""

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHBoxLayout, QVBoxLayout, QWidget

from jarvis.widgets.label import Label


class UserSection(QWidget):
    """A rounded card showing a placeholder avatar and session label."""

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setObjectName("userSection")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        avatar = QWidget(self)
        avatar.setObjectName("userAvatar")
        avatar.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        avatar.setFixedSize(36, 36)
        avatar_layout = QHBoxLayout(avatar)
        avatar_layout.setContentsMargins(0, 0, 0, 0)
        glyph = Label("\U0001F464", role="body")
        glyph.setObjectName("userAvatarGlyph")
        glyph.setAlignment(Qt.AlignmentFlag.AlignCenter)
        avatar_layout.addWidget(glyph)

        title = Label("Guest", role="body")
        subtitle = Label("Local session", role="caption", muted=True)

        text_layout = QVBoxLayout()
        text_layout.setContentsMargins(0, 0, 0, 0)
        text_layout.setSpacing(2)
        text_layout.addWidget(title)
        text_layout.addWidget(subtitle)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)
        layout.addWidget(avatar)
        layout.addLayout(text_layout)
        layout.addStretch()
