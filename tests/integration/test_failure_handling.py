"""
Integration tests for firmware build failure handling.
"""

import logging

import pytest

pytestmark = pytest.mark.integration


def test_successful_command_exit_code(run_builder_command):
    """
    Verify successful Docker commands return exit code zero.
    """

    result = run_builder_command("echo 'Firmware build successful'")

    assert result.returncode == 0
    assert "Firmware build successful" in result.stdout


def test_failed_command_exit_code(run_builder_command):
    """
    Verify failed Docker commands return a non-zero exit code.
    """

    result = run_builder_command(
        "bash -c 'echo Firmware build failed >&2; exit 1'"
    )

    assert result.returncode != 0
    assert "Firmware build failed" in result.stderr


def test_failed_command_error_logging(run_builder_command, caplog):
    """
    Verify failed commands generate ERROR-level log entries.
    """

    with caplog.at_level(logging.ERROR, logger="firmware_tests"):
        result = run_builder_command("exit 1")

    assert result.returncode != 0

    assert any(
        record.levelno == logging.ERROR
        and "Builder command failed" in record.getMessage()
        for record in caplog.records
    )
