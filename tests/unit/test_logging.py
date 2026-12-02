"""
Tests for centralized logging configuration.
"""

import pytest

pytestmark = pytest.mark.unit


def test_centralized_logging(test_logger):
    """
    Verify that the centralized logger is available and functional.
    """

    test_logger.info("Pytest logging integration test started")
    test_logger.warning("Sample firmware compiler warning")
    test_logger.error("Sample firmware build error")

    assert test_logger.name == "firmware_tests"
    assert test_logger.level == 10
    assert len(test_logger.handlers) == 2
