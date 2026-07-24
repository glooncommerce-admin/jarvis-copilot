"""A titled section within the context panel, e.g. "Uploaded Files"."""

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QVBoxLayout, QWidget

from jarvis.ui.theme import Spacing
from jarvis.widgets.label import Label


class PanelSection(QWidget):
    """A section title above a bordered body showing its current empty state."""

    def __init__(self, title: str, empty_text: str, parent=None) -> None:
        super().__init__(parent)
        self.setObjectName("panelSection")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(Spacing.XS)

        heading = Label(title.upper(), role="caption", muted=True)
        layout.addWidget(heading)

        body = QWidget(self)
        body.setObjectName("panelSectionBody")
        body.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        body_layout = QVBoxLayout(body)
        body_layout.setContentsMargins(Spacing.SM, Spacing.SM, Spacing.SM, Spacing.SM)
        body_layout.addWidget(Label(empty_text, role="caption", muted=True))
        layout.addWidget(body)
