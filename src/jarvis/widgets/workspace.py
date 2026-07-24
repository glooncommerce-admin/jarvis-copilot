"""Central workspace: empty state exactly as defined in UI_SPEC.md.

The workspace is where AI-generated response blocks will render once Claude
integration exists (out of scope here). Until then it shows the empty
state: a welcome message, suggested prompts, and inactive previews of the
response block types Claude will be able to produce.
"""

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QGridLayout, QVBoxLayout, QWidget

from jarvis.ui.theme import Spacing
from jarvis.widgets.label import Label
from jarvis.widgets.placeholder_card import PlaceholderCard
from jarvis.widgets.suggested_prompt_card import SuggestedPromptCard

_SUGGESTED_PROMPTS = (
    ("\U0001F4CB", "Daily Highlights"),
    ("\U0001F4CA", "Executive Dashboard"),
    ("\U0001F4B0", "Financial Summary"),
    ("\U0001F3C6", "Top Products"),
)

_RESPONSE_TYPES = (
    ("\U0001F4C4", "Executive Summary"),
    ("\U0001F4C8", "Sales Dashboard"),
    ("\U0001F52E", "Forecast"),
    ("\U0001F4A1", "Recommendations"),
)

_PROMPT_COLUMNS = 2
_CARD_COLUMNS = 4


class Workspace(QWidget):
    """The central, growing column that hosts the AI-generated workspace."""

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setObjectName("workspace")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(Spacing.XL, Spacing.XL, Spacing.XL, Spacing.XL)
        layout.setSpacing(Spacing.LG)
        layout.addStretch()

        title = Label("Good morning", role="display")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle = Label(
            "What would you like to analyze today?", role="h3", muted=True
        )
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)
        layout.addWidget(subtitle)

        prompts_grid = QGridLayout()
        prompts_grid.setSpacing(Spacing.XS)
        for index, (glyph, text) in enumerate(_SUGGESTED_PROMPTS):
            row, column = divmod(index, _PROMPT_COLUMNS)
            prompts_grid.addWidget(SuggestedPromptCard(glyph, text, self), row, column)
        layout.addLayout(prompts_grid)

        layout.addSpacing(Spacing.MD)
        layout.addWidget(Label("What JARVIS can generate", role="caption", muted=True))

        cards_grid = QGridLayout()
        cards_grid.setSpacing(Spacing.XS)
        for index, (glyph, title_text) in enumerate(_RESPONSE_TYPES):
            row, column = divmod(index, _CARD_COLUMNS)
            cards_grid.addWidget(PlaceholderCard(glyph, title_text, self), row, column)
        layout.addLayout(cards_grid)

        layout.addStretch()
