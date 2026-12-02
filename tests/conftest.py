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
    return tmp_path / "firmware-build"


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
    """Execute a command inside Docker with the project mounted."""

    def _run(command):
        return subprocess.run(
            [
                "docker",
                "run",
                "--rm",
                "-v",
                f"{project_root}:/workspace",
                "-w",
                "/workspace",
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
