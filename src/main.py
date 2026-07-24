"""Entry point for the JARVIS Copilot desktop application."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from jarvis.app import run


def main() -> None:
    sys.exit(run())


if __name__ == "__main__":
    main()
