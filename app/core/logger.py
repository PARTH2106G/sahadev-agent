"""Logging helpers for SAHADEV."""

import logging
from typing import Optional

from app.config import get_settings


LOG_FORMAT = "%(asctime)s | %(levelname)s | %(name)s | %(message)s"


def configure_logging(level: Optional[str] = None) -> None:
    """Configure global logging."""

    selected_level = (level or get_settings().log_level).upper()
    logging.basicConfig(level=selected_level, format=LOG_FORMAT)


def get_logger(name: str) -> logging.Logger:
    """Return a module logger."""

    return logging.getLogger(name)
