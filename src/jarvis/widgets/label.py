"""Typography label used everywhere text is rendered."""

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel


class Label(QLabel):
    """A QLabel whose typography is driven entirely by the centralized theme.

    ``role`` selects the type scale (display, h1, h2, h3, body, caption) and
    ``muted`` switches the color to the secondary text tone. Both are read
    by the QSS in ``jarvis.ui.theme`` via Qt dynamic properties.
    """

    def __init__(
        self,
        text: str = "",
        role: str = "body",
        muted: bool = False,
        parent=None,
    ) -> None:
        super().__init__(text, parent)
        self.setProperty("role", role)
        self.setProperty("muted", "true" if muted else "false")
        self.setTextInteractionFlags(Qt.TextInteractionFlag.NoTextInteraction)
        self.setWordWrap(True)
