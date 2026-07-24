"""Centralized visual theme for JARVIS Copilot.

Every design token (color, spacing, radius, typography) and every piece of
QSS lives in this module. Widgets never set inline styles — they set object
names and Qt dynamic properties, and this stylesheet renders them. This is
the single source of truth for the application's appearance, matching
DESIGN_SYSTEM.md.
"""

from __future__ import annotations


class Color:
    """DESIGN_SYSTEM.md color tokens."""

    BACKGROUND = "#0B0D12"
    SURFACE = "#141821"
    SURFACE_ELEVATED = "#1B202C"
    BORDER = "#262B38"

    PRIMARY = "#5B8CFF"
    PRIMARY_MUTED = "#2B3A66"
    SECONDARY = "#8F9BB8"

    SUCCESS = "#3DDC84"
    WARNING = "#F5A623"
    ERROR = "#FF5C6C"

    TEXT_PRIMARY = "#F5F6FA"
    TEXT_SECONDARY = "#8A8F9C"


class Spacing:
    """DESIGN_SYSTEM.md spacing scale, in pixels."""

    XS = 8
    SM = 16
    MD = 24
    LG = 32
    XL = 48
    XXL = 64


class Radius:
    """DESIGN_SYSTEM.md radius scale, in pixels."""

    SM = 8
    MD = 12
    LG = 16


class FontSize:
    """DESIGN_SYSTEM.md typography scale, in pixels."""

    DISPLAY = 34
    H1 = 26
    H2 = 20
    H3 = 16
    BODY = 14
    CAPTION = 12


FONT_FAMILY = "-apple-system, 'SF Pro Display', 'Helvetica Neue', sans-serif"

# Fixed region dimensions for the three-column layout.
HEADER_HEIGHT = 64
SIDEBAR_WIDTH = 260
CONTEXT_PANEL_WIDTH = 320
PROMPT_BAR_HEIGHT = 96

STYLESHEET = f"""
QWidget {{
    background-color: {Color.BACKGROUND};
    color: {Color.TEXT_PRIMARY};
    font-family: {FONT_FAMILY};
    border: none;
}}

/* ---------- Typography ---------- */

QLabel {{
    background-color: transparent;
}}

QLabel[role="display"] {{
    font-size: {FontSize.DISPLAY}px;
    font-weight: 700;
    color: {Color.TEXT_PRIMARY};
}}

QLabel[role="h1"] {{
    font-size: {FontSize.H1}px;
    font-weight: 700;
    color: {Color.TEXT_PRIMARY};
}}

QLabel[role="h2"] {{
    font-size: {FontSize.H2}px;
    font-weight: 600;
    color: {Color.TEXT_PRIMARY};
}}

QLabel[role="h3"] {{
    font-size: {FontSize.H3}px;
    font-weight: 600;
    color: {Color.TEXT_PRIMARY};
}}

QLabel[role="body"] {{
    font-size: {FontSize.BODY}px;
    font-weight: 400;
    color: {Color.TEXT_PRIMARY};
}}

QLabel[role="caption"] {{
    font-size: {FontSize.CAPTION}px;
    font-weight: 500;
    color: {Color.TEXT_SECONDARY};
}}

QLabel[muted="true"] {{
    color: {Color.TEXT_SECONDARY};
}}

/* ---------- Sidebar ---------- */

QWidget#sidebar {{
    background-color: {Color.SURFACE};
    border-right: 1px solid {Color.BORDER};
}}

QWidget#logoMark {{
    background-color: {Color.PRIMARY};
    border-radius: {Radius.SM}px;
}}

QLabel#logoGlyph {{
    color: {Color.TEXT_PRIMARY};
    font-size: {FontSize.H3}px;
    font-weight: 700;
}}

QPushButton#navItem {{
    background-color: transparent;
    color: {Color.TEXT_SECONDARY};
    text-align: left;
    padding: {Spacing.XS}px {Spacing.SM}px;
    border-radius: {Radius.SM}px;
    font-size: {FontSize.BODY}px;
}}

QPushButton#navItem:hover {{
    background-color: {Color.SURFACE_ELEVATED};
    color: {Color.TEXT_PRIMARY};
}}

QWidget#userSection {{
    background-color: {Color.SURFACE_ELEVATED};
    border-radius: {Radius.MD}px;
}}

QWidget#userAvatar {{
    background-color: {Color.PRIMARY_MUTED};
    border-radius: {Radius.MD}px;
}}

QLabel#userAvatarGlyph {{
    font-size: {FontSize.H3}px;
}}

/* ---------- Header ---------- */

QWidget#header {{
    background-color: {Color.BACKGROUND};
    border-bottom: 1px solid {Color.BORDER};
}}

QWidget#statusDot {{
    border-radius: 4px;
}}

QWidget#statusDot[status="ready"] {{
    background-color: {Color.SUCCESS};
}}

QWidget#badge {{
    background-color: {Color.SURFACE_ELEVATED};
    border: 1px solid {Color.BORDER};
    border-radius: {Radius.LG}px;
}}

/* ---------- Workspace ---------- */

QWidget#workspace {{
    background-color: {Color.BACKGROUND};
}}

QPushButton#suggestedPromptCard {{
    background-color: {Color.SURFACE};
    border: 1px solid {Color.BORDER};
    border-radius: {Radius.MD}px;
    color: {Color.TEXT_PRIMARY};
    font-size: {FontSize.BODY}px;
    text-align: left;
    padding: {Spacing.SM}px;
}}

QPushButton#suggestedPromptCard:hover {{
    background-color: {Color.SURFACE_ELEVATED};
    border: 1px solid {Color.PRIMARY};
}}

QWidget#placeholderCard {{
    background-color: {Color.SURFACE};
    border: 1px dashed {Color.BORDER};
    border-radius: {Radius.MD}px;
}}

/* ---------- Context Panel ---------- */

QWidget#contextPanel {{
    background-color: {Color.SURFACE};
    border-left: 1px solid {Color.BORDER};
}}

QWidget#panelSection {{
    background-color: transparent;
}}

QWidget#panelSectionBody {{
    background-color: {Color.SURFACE_ELEVATED};
    border: 1px solid {Color.BORDER};
    border-radius: {Radius.MD}px;
}}

/* ---------- Prompt Bar ---------- */

QWidget#promptBar {{
    background-color: {Color.SURFACE};
    border-top: 1px solid {Color.BORDER};
}}

QWidget#promptBarField {{
    background-color: {Color.SURFACE_ELEVATED};
    border: 1px solid {Color.BORDER};
    border-radius: {Radius.LG}px;
}}

QWidget#promptBarField:focus-within {{
    border: 1px solid {Color.PRIMARY};
}}

QLineEdit#promptInput {{
    background-color: transparent;
    border: none;
    color: {Color.TEXT_PRIMARY};
    font-size: {FontSize.BODY}px;
}}

QPushButton#iconButton {{
    background-color: transparent;
    border-radius: {Radius.SM}px;
    font-size: {FontSize.H3}px;
    color: {Color.TEXT_SECONDARY};
}}

QPushButton#iconButton:hover {{
    background-color: {Color.SURFACE};
    color: {Color.TEXT_PRIMARY};
}}

QPushButton#iconButton[variant="primary"] {{
    background-color: {Color.PRIMARY};
    color: {Color.TEXT_PRIMARY};
}}

QPushButton#iconButton[variant="primary"]:hover {{
    background-color: {Color.PRIMARY};
}}
"""
