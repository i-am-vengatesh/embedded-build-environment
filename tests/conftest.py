"""
Shared Pytest fixtures for embedded firmware build testing.
"""

import logging
import subprocess
import time
from pathlib import Path

import pytest

from utils.logging_config import configure_logging


PROJECT_ROOT = Path(__file__).resolve().parents[1]

BUILDER_IMAGE = "embedded-build-environment:builder-5.0"

logger = configure_logging()


@pytest.fixture(scope="session")
def project_root():
    """Return the absolute project root directory."""
    return PROJECT_ROOT


@pytest.fixture(scope="session")
def builder_image():
    """Return the Docker builder image name."""
    return BUILDER_IMAGE


@pytest.fixture(scope="session")
def docker_available():
    """Verify that Docker daemon is running and accessible."""

    command = [
        "docker",
        "info",
        "--format",
        "{{.ServerVersion}}",
    ]

    logger.info("Checking Docker daemon availability")

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=30,
        )
    except subprocess.TimeoutExpired:
        logger.exception("Docker daemon availability check timed out")
        pytest.fail("Docker daemon availability check timed out.")

    if result.returncode != 0:
        logger.error("Docker daemon is unavailable: %s", result.stderr)
        pytest.fail(
            f"Docker daemon is unavailable.\n"
            f"Error: {result.stderr}"
        )

    logger.info("Docker daemon is available. Version: %s", result.stdout.strip())

    return result.stdout.strip()


@pytest.fixture
def build_dir(tmp_path):
    """Provide an isolated temporary firmware build directory."""
    directory = tmp_path / "firmware-build"
    directory.mkdir(parents=True, exist_ok=True)
    return directory


@pytest.fixture
def run_builder_command(builder_image):
    """Execute and log a command inside the ARM builder container."""

    def _run(command):
        docker_command = [
            "docker",
            "run",
            "--rm",
            "--entrypoint",
            "/bin/bash",
            builder_image,
            "-c",
            command,
        ]

        logger.info("Starting builder command: %s", command)

        start_time = time.perf_counter()

        try:
            result = subprocess.run(
                docker_command,
                capture_output=True,
                text=True,
                timeout=120,
            )
        except subprocess.TimeoutExpired:
            duration = time.perf_counter() - start_time
            logger.exception(
                "Builder command timed out after %.2f seconds: %s",
                duration,
                command,
            )
            raise

        duration = time.perf_counter() - start_time

        logger.info(
            "Builder command completed with exit code %s in %.2f seconds",
            result.returncode,
            duration,
        )

        if result.stdout:
            logger.debug("Builder STDOUT:\n%s", result.stdout)

        if result.stderr:
            logger.warning("Builder STDERR:\n%s", result.stderr)

        if result.returncode != 0:
            logger.error("Builder command failed: %s", command)

        return result

    return _run


@pytest.fixture
def run_project_builder_command(builder_image, project_root):
    """Execute and log project build commands inside Docker."""

    def _run(command, build_dir=None):
        docker_command = [
            "docker",
            "run",
            "--rm",
            "-v",
            f"{project_root}:/workspace",
        ]

        if build_dir is not None:
            docker_command.extend([
                "-v",
                f"{build_dir}:/build",
            ])

        docker_command.extend([
            "-w",
            "/workspace",
            "--entrypoint",
            "/bin/bash",
            builder_image,
            "-c",
            command,
        ])

        logger.info("Starting project builder command: %s", command)

        start_time = time.perf_counter()

        try:
            result = subprocess.run(
                docker_command,
                capture_output=True,
                text=True,
                timeout=120,
            )
        except subprocess.TimeoutExpired:
            duration = time.perf_counter() - start_time
            logger.exception(
                "Project builder command timed out after %.2f seconds: %s",
                duration,
                command,
            )
            raise

        duration = time.perf_counter() - start_time

        logger.info(
            "Project builder command completed with exit code %s in %.2f seconds",
            result.returncode,
            duration,
        )

        if result.stdout:
            logger.debug("Project builder STDOUT:\n%s", result.stdout)

        if result.stderr:
            logger.warning("Project builder STDERR:\n%s", result.stderr)

        if result.returncode != 0:
            logger.error("Project builder command failed: %s", command)

        return result

    return _run


@pytest.fixture(scope="session")
def test_logger():
    """Provide a centralized logger for all firmware tests."""
    return configure_logging()
