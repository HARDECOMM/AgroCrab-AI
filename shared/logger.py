"""
==========================================================
AgroCrab Logger

Central logging configuration.

All agents use this logger.
==========================================================
"""

from __future__ import annotations

import logging
import sys


LOGGER_NAME = "AgroCrab"


def get_logger(name: str = LOGGER_NAME) -> logging.Logger:
    """
    Return a configured logger.
    """

    logger = logging.getLogger(name)

    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)

    logger.addHandler(console_handler)

    logger.propagate = False

    return logger


logger = get_logger()