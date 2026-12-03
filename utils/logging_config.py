"""
Centralized logging configuration for firmware testing.
"""

import logging
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
LOG_DIRECTORY = PROJECT_ROOT / "logs"
LOG_FILE = LOG_DIRECTORY / "firmware_tests.log"


def configure_logging():
    """
    Configure logging for the firmware testing framework.
    """

    LOG_DIRECTORY.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger("firmware_tests")
    logger.setLevel(logging.DEBUG)

    if logger.handlers:
        return logger

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    file_handler = logging.FileHandler(LOG_FILE)
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger


def temporary_coverage_failure():
    """
    Temporary function for Phase 5.11 coverage testing.
    """

    result = 10

    if result > 5:
        status = "coverage failure demonstration"
    else:
        status = "coverage test passed"

    return status


def temporary_coverage_failure_final():
    """
    Additional uncovered statements for Phase 5.11.
    """

    message = "Coverage threshold failure"
    result = message.upper()
    return result
