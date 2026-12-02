"""
Unit tests for embedded firmware build configuration.
"""

import pytest

pytestmark = pytest.mark.unit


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


def validate_firmware_config(config):
    """
    Validate firmware configuration values and required keys.
    """

    expected_config = {
        "architecture": "ARM Cortex-M4",
        "compiler": "arm-none-eabi-gcc",
        "compiler_version": "13.2.1",
        "build_system": "CMake",
        "generator": "Ninja",
    }

    for key, expected_value in expected_config.items():

        if key not in config:
            raise ValueError(f"Missing configuration key: {key}")

        if config[key] != expected_value:
            raise ValueError(
                f"Invalid {key}: expected {expected_value}, "
                f"got {config[key]}"
            )

    return True


@pytest.mark.parametrize(
    "config_key, expected_value",
    [
        ("architecture", "ARM Cortex-M4"),
        ("compiler", "arm-none-eabi-gcc"),
        ("compiler_version", "13.2.1"),
        ("build_system", "CMake"),
        ("generator", "Ninja"),
    ],
)
def test_firmware_config(config_key, expected_value):
    """
    Validate valid firmware configuration values.
    """

    config = get_firmware_config()

    assert validate_firmware_config(config) is True
    assert config[config_key] == expected_value


@pytest.mark.parametrize(
    "config_key, invalid_value",
    [
        ("architecture", "ARM Cortex-M7"),
        ("compiler", "gcc"),
        ("compiler_version", "12.3.1"),
        ("build_system", "Make"),
        ("generator", "Unix Makefiles"),
    ],
)
def test_invalid_firmware_config(config_key, invalid_value):
    """
    Verify invalid firmware configuration values are rejected.
    """

    config = get_firmware_config()
    config[config_key] = invalid_value

    with pytest.raises(ValueError, match=f"Invalid {config_key}"):
        validate_firmware_config(config)


def test_missing_firmware_config_key():
    """
    Verify missing firmware configuration keys are rejected.
    """

    config = get_firmware_config()
    del config["compiler"]

    with pytest.raises(ValueError, match="Missing configuration key"):
        validate_firmware_config(config)

