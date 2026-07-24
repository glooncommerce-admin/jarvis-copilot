"""Fixed bottom prompt bar: text input, attach, voice, send.

UI_SPEC.md: the prompt bar is permanently visible and never moves.
"""

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHBoxLayout, QLineEdit, QWidget

from jarvis.ui.theme import PROMPT_BAR_HEIGHT, Spacing
from jarvis.widgets.icon_button import IconButton


class PromptBar(QWidget):
    """The permanent, fixed-height message composer."""

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setObjectName("promptBar")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setFixedHeight(PROMPT_BAR_HEIGHT)

        self.attach_button = IconButton("\U0001F4CE", tooltip="Attach files")
        self.voice_button = IconButton("\U0001F399", tooltip="Voice input")
        self.send_button = IconButton("➤", tooltip="Send", variant="primary")

        self.input_field = QLineEdit(self)
        self.input_field.setObjectName("promptInput")
        self.input_field.setPlaceholderText("Ask JARVIS about your business...")

        field = QWidget(self)
        field.setObjectName("promptBarField")
        field.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        field_layout = QHBoxLayout(field)
        field_layout.setContentsMargins(Spacing.SM, Spacing.XS, Spacing.XS, Spacing.XS)
        field_layout.setSpacing(Spacing.XS)
        field_layout.addWidget(self.attach_button)
        field_layout.addWidget(self.input_field, 1)
        field_layout.addWidget(self.voice_button)
        field_layout.addWidget(self.send_button)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(Spacing.MD, Spacing.SM, Spacing.MD, Spacing.SM)
        layout.addWidget(field)
