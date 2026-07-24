"""Centralized visual theme for JARVIS Copilot.

All widget styling flows through the stylesheet defined here so the
application has a single, consistent source of truth for its appearance.
"""

BACKGROUND = "#0F1115"
SURFACE = "#161922"
TEXT_PRIMARY = "#F5F6FA"
TEXT_SECONDARY = "#8A8F9C"
ACCENT = "#5B8CFF"

FONT_FAMILY = "-apple-system, 'SF Pro Display', 'Helvetica Neue', sans-serif"

STYLESHEET = f"""
QWidget {{
    background-color: {BACKGROUND};
    color: {TEXT_PRIMARY};
    font-family: {FONT_FAMILY};
}}

QLabel#welcomeTitle {{
    font-size: 42px;
    font-weight: 600;
    color: {TEXT_PRIMARY};
}}

QLabel#welcomeSubtitle {{
    font-size: 18px;
    font-weight: 400;
    color: {TEXT_SECONDARY};
}}
"""
