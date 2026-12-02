"""
Shared Pytest fixtures for embedded firmware build testing.
"""

import subprocess
from pathlib import Path

import pytest


PROJECT_ROOT = Path(__file__).resolve().parents[1]

BUILDER_IMAGE = "embedded-build-environment:builder-5.0"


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
    """Verify that the Docker daemon is accessible."""

    result = subprocess.run(
        ["docker", "info", "--format", "{{.ServerVersion}}"],
        capture_output=True,
        text=True,
        timeout=30,
    )

    if result.returncode != 0:
        pytest.fail(
            f"Docker daemon is unavailable.\n"
            f"Error: {result.stderr}"
        )

    return result.stdout.strip()


@pytest.fixture
def build_dir(tmp_path):
    """Provide an isolated temporary firmware build directory."""
    directory = tmp_path / "firmware-build"
    directory.mkdir(parents=True, exist_ok=True)
    return directory


@pytest.fixture
def run_builder_command(builder_image):
    """Execute a command inside the ARM builder container."""

    def _run(command):
        return subprocess.run(
            [
                "docker",
                "run",
                "--rm",
                "--entrypoint",
                "/bin/bash",
                builder_image,
                "-c",
                command,
            ],
            capture_output=True,
            text=True,
            timeout=120,
        )

    return _run


@pytest.fixture
def run_project_builder_command(builder_image, project_root):
    """Execute commands inside Docker with optional build directory mounting."""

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

        return subprocess.run(
            docker_command,
            capture_output=True,
            text=True,
            timeout=120,
        )

    return _run


from utils.logging_config import configure_logging


@pytest.fixture(scope="session")
def test_logger():
    """
    Provide a centralized logger for all firmware tests.
    """

    return configure_logging()
