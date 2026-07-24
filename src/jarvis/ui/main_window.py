"""Main application window for JARVIS Copilot."""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel, QMainWindow, QVBoxLayout, QWidget

WINDOW_TITLE = "JARVIS Copilot"
MINIMUM_WIDTH = 1200
MINIMUM_HEIGHT = 800


class MainWindow(QMainWindow):
    """Top-level window hosting the JARVIS Copilot experience."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle(WINDOW_TITLE)
        self.setMinimumSize(MINIMUM_WIDTH, MINIMUM_HEIGHT)
        self._build_welcome_screen()

    def _build_welcome_screen(self) -> None:
        title = QLabel("JARVIS Copilot")
        title.setObjectName("welcomeTitle")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        subtitle = QLabel("Your AI Business Copilot")
        subtitle.setObjectName("welcomeSubtitle")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.setSpacing(12)
        layout.addWidget(title)
        layout.addWidget(subtitle)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)
