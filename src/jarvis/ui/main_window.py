"""Main application window for JARVIS Copilot.

Composes the permanent five-region layout defined in UI_SPEC.md: header,
sidebar, workspace, context panel, and prompt bar. This module only arranges
reusable widgets from ``jarvis.widgets`` — it never builds ad-hoc UI itself.
"""

from PySide6.QtWidgets import QHBoxLayout, QMainWindow, QVBoxLayout, QWidget

from jarvis.widgets.context_panel import ContextPanel
from jarvis.widgets.header import Header
from jarvis.widgets.prompt_bar import PromptBar
from jarvis.widgets.sidebar import Sidebar
from jarvis.widgets.workspace import Workspace

WINDOW_TITLE = "JARVIS Copilot"
MINIMUM_WIDTH = 1280
MINIMUM_HEIGHT = 800

WORKSPACE_TITLE = "Home"
MODEL_NAME = "Claude Sonnet 5"


class MainWindow(QMainWindow):
    """Top-level window hosting the JARVIS Copilot experience."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle(WINDOW_TITLE)
        self.setMinimumSize(MINIMUM_WIDTH, MINIMUM_HEIGHT)
        self.setCentralWidget(self._build_shell())

    def _build_shell(self) -> QWidget:
        shell = QWidget(self)

        layout = QVBoxLayout(shell)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        layout.addWidget(Header(WORKSPACE_TITLE, MODEL_NAME, shell))
        layout.addWidget(self._build_body(shell), 1)
        layout.addWidget(PromptBar(shell))

        return shell

    def _build_body(self, parent: QWidget) -> QWidget:
        body = QWidget(parent)

        layout = QHBoxLayout(body)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        layout.addWidget(Sidebar(body))
        layout.addWidget(Workspace(body), 1)
        layout.addWidget(ContextPanel(body))

        return body
