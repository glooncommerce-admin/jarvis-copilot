"""Fixed right context panel: uploaded files, active context, suggested actions.

UI_SPEC.md: the context panel provides context and never becomes the
primary workspace.
"""

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QVBoxLayout, QWidget

from jarvis.ui.theme import CONTEXT_PANEL_WIDTH, Spacing
from jarvis.widgets.panel_section import PanelSection


class ContextPanel(QWidget):
    """The permanent, fixed-width right rail."""

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setObjectName("contextPanel")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setFixedWidth(CONTEXT_PANEL_WIDTH)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(Spacing.SM, Spacing.SM, Spacing.SM, Spacing.SM)
        layout.setSpacing(Spacing.MD)

        layout.addWidget(
            PanelSection("Uploaded Files", "No files uploaded yet", self)
        )
        layout.addWidget(
            PanelSection("Active Context", "No active context", self)
        )
        layout.addWidget(
            PanelSection("Suggested Actions", "No suggestions yet", self)
        )

        layout.addStretch()
