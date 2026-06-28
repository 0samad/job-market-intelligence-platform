#!/usr/bin/env python3
"""Job Market Intelligence Platform - Entry Point."""

from __future__ import annotations

import sys
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parent
    sys.path.insert(0, str(root))

    from utils.logger import setup_logger
    setup_logger()

    from dashboard.app import app
    app()


if __name__ == "__main__":
    main()
