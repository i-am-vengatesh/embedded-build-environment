"""
Unit tests for embedded firmware build configuration.
"""


def get_firmware_config():
    """
    Return firmware build configuration.
    """
    return {
        "architecture": "ARM Cortex-M4",
        "compiler": "arm-none-eabi-gcc",
        "compiler_version": "13.2.1",
        "build_system": "CMake",
        "generator": "Ninja",
    }


def test_firmware_architecture():
    config = get_firmware_config()

    assert config["architecture"] == "ARM Cortex-M4"


def test_firmware_compiler():
    config = get_firmware_config()

    assert config["compiler"] == "arm-none-eabi-gcc"


def test_firmware_compiler_version():
    config = get_firmware_config()

    assert config["compiler_version"] == "13.2.1"


def test_firmware_build_system():
    config = get_firmware_config()

    assert config["build_system"] == "CMake"


def test_firmware_generator():
    config = get_firmware_config()

    assert config["generator"] == "Ninja"
