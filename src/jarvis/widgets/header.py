"""Fixed top header: workspace title, AI status, model badge.

UI_SPEC.md: the header never contains navigation.
"""

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHBoxLayout, QWidget

from jarvis.ui.theme import HEADER_HEIGHT, Spacing
from jarvis.widgets.badge import Badge
from jarvis.widgets.label import Label


class Header(QWidget):
    """The permanent, fixed-height top bar."""

    def __init__(self, workspace_title: str, model_name: str, parent=None) -> None:
        super().__init__(parent)
        self.setObjectName("header")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setFixedHeight(HEADER_HEIGHT)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(Spacing.MD, 0, Spacing.MD, 0)
        layout.setSpacing(Spacing.SM)

        layout.addWidget(Label(workspace_title, role="h2"))
        layout.addStretch()
        layout.addWidget(Badge("Ready", status="ready"), 0, Qt.AlignmentFlag.AlignVCenter)
        layout.addWidget(Badge(model_name), 0, Qt.AlignmentFlag.AlignVCenter)
