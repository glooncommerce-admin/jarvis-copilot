"""Application bootstrap for JARVIS Copilot."""

import sys

from PySide6.QtWidgets import QApplication

from jarvis.ui.main_window import MainWindow
from jarvis.ui.theme import STYLESHEET


def run() -> int:
    """Create the QApplication, show the main window, and start the event loop."""
    app = QApplication(sys.argv)
    app.setApplicationName("JARVIS Copilot")
    app.setStyleSheet(STYLESHEET)

    window = MainWindow()
    _center_on_screen(window)
    window.show()

    return app.exec()


def _center_on_screen(window: MainWindow) -> None:
    screen = window.screen()
    if screen is None:
        return
    screen_geometry = screen.availableGeometry()
    frame_geometry = window.frameGeometry()
    frame_geometry.moveCenter(screen_geometry.center())
    window.move(frame_geometry.topLeft())
