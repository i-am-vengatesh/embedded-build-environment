"""
Integration tests for the embedded firmware build environment.

These tests verify Docker availability and the ARM firmware
builder image before executing actual firmware compilation.
"""

def test_docker_daemon_available(docker_available):
    """
    Verify that Docker daemon is running and accessible.
    """

    assert docker_available, "Docker server version is empty."


def test_builder_image_exists(builder_image):
    """
    Verify that the embedded firmware builder image exists.
    """

    import subprocess

    result = subprocess.run(
        ["docker", "image", "inspect", builder_image],
        capture_output=True,
        text=True,
        timeout=30,
    )

    assert result.returncode == 0, (
        f"Builder image {builder_image} is unavailable.\n"
        f"Error: {result.stderr}"
    )


def test_arm_gcc_available(run_builder_command):
    """
    Verify that ARM GCC is installed inside the builder container.
    """

    result = run_builder_command("arm-none-eabi-gcc --version")

    assert result.returncode == 0, (
        f"ARM GCC is unavailable.\n"
        f"Error: {result.stderr}"
    )

    assert "arm-none-eabi-gcc" in result.stdout


def test_arm_gcc_version(run_builder_command):
    """
    Verify the expected ARM GCC compiler version.
    """

    result = run_builder_command("arm-none-eabi-gcc --version")

    assert result.returncode == 0, result.stderr

    assert "13.2.1" in result.stdout, (
        f"Expected ARM GCC 13.2.1.\n"
        f"Actual output: {result.stdout}"
    )


def test_arm_gcc_target_architecture(run_builder_command):
    """
    Verify that ARM GCC targets the bare-metal ARM architecture.
    """

    result = run_builder_command("arm-none-eabi-gcc -dumpmachine")

    assert result.returncode == 0, result.stderr

    assert result.stdout.strip() == "arm-none-eabi", (
        f"Unexpected compiler target: {result.stdout.strip()}"
    )


def test_cmake_available(run_builder_command):
    """
    Verify CMake is installed inside the builder container.
    """

    result = run_builder_command("cmake --version")

    assert result.returncode == 0, (
        f"CMake is unavailable.\nError: {result.stderr}"
    )

    assert "cmake version" in result.stdout


def test_cmake_configuration(run_project_builder_command):
    """
    Verify CMake can configure the ARM firmware project using Ninja.
    """

    command = (
        "cmake -S /workspace "
        "-B /tmp/firmware-cmake-integration "
        "-G Ninja "
        "-DCMAKE_TOOLCHAIN_FILE="
        "/workspace/cmake/arm-none-eabi-toolchain.cmake "
        "-DCMAKE_BUILD_TYPE=Release"
    )

    result = run_project_builder_command(command)

    assert result.returncode == 0, (
        "ARM firmware CMake configuration failed.\n"
        f"STDOUT:\n{result.stdout}\n"
        f"STDERR:\n{result.stderr}"
    )

    assert "Build files have been written to" in result.stdout


def test_ninja_build_generation(run_project_builder_command):
    """
    Verify CMake generates valid Ninja build files
    and exposes the expected firmware build targets.
    """

    command = (
        "cmake -S /workspace "
        "-B /tmp/firmware-ninja-integration "
        "-G Ninja "
        "-DCMAKE_TOOLCHAIN_FILE="
        "/workspace/cmake/arm-none-eabi-toolchain.cmake "
        "-DCMAKE_BUILD_TYPE=Release "
        "&& ninja -C /tmp/firmware-ninja-integration -t targets"
    )

    result = run_project_builder_command(command)

    assert result.returncode == 0, (
        "Ninja build generation failed.\n"
        f"STDOUT:\n{result.stdout}\n"
        f"STDERR:\n{result.stderr}"
    )

    assert "firmware_bin" in result.stdout, (
        "Expected firmware_bin target was not generated.\n"
        f"Ninja targets:\n{result.stdout}"
    )


def test_firmware_compilation(run_project_builder_command):
    """
    Verify that the ARM firmware can be compiled inside Docker
    and that both ELF and BIN artifacts are generated.
    """

    build_dir = "/tmp/firmware-build-integration"

    command = (
        "cmake -S /workspace "
        f"-B {build_dir} "
        "-G Ninja "
        "-DCMAKE_TOOLCHAIN_FILE="
        "/workspace/cmake/arm-none-eabi-toolchain.cmake "
        "-DCMAKE_BUILD_TYPE=Release "
        "&& cmake --build "
        f"{build_dir} "
        "--target firmware_bin --verbose "
        "&& test -s "
        f"{build_dir}/firmware "
        "&& test -s "
        f"{build_dir}/firmware.bin "
        "&& echo 'ELF artifact verified' "
        "&& echo 'BIN artifact verified'"
    )

    result = run_project_builder_command(command)

    assert result.returncode == 0, (
        "ARM firmware compilation failed.\n"
        f"STDOUT:\n{result.stdout}\n"
        f"STDERR:\n{result.stderr}"
    )

    assert "ELF artifact verified" in result.stdout
    assert "BIN artifact verified" in result.stdout


def test_firmware_artifact_verification(run_project_builder_command):
    """
    Verify the generated ARM ELF and BIN firmware artifacts.

    Validate ELF architecture, executable metadata,
    and firmware section sizes.
    """

    build_dir = "/tmp/firmware-artifact-verification"

    command = (
        "cmake -S /workspace "
        f"-B {build_dir} "
        "-G Ninja "
        "-DCMAKE_TOOLCHAIN_FILE="
        "/workspace/cmake/arm-none-eabi-toolchain.cmake "
        "-DCMAKE_BUILD_TYPE=Release "
        "&& cmake --build "
        f"{build_dir} --target firmware_bin "
        "&& test -s "
        f"{build_dir}/firmware "
        "&& test -s "
        f"{build_dir}/firmware.bin "
        "&& echo '========== ELF HEADER ==========' "
        "&& arm-none-eabi-readelf -h "
        f"{build_dir}/firmware "
        "| grep -E 'Class:|Machine:' "
        "&& echo '========== FIRMWARE SIZE ==========' "
        "&& arm-none-eabi-size "
        f"{build_dir}/firmware "
        "&& echo '========== BIN FILE SIZE ==========' "
        "&& wc -c "
        f"{build_dir}/firmware.bin "
        "&& echo 'ELF architecture verified' "
        "&& echo 'Firmware artifacts verified'"
    )

    result = run_project_builder_command(command)

    assert result.returncode == 0, (
        "Firmware artifact verification failed.\n"
        f"STDOUT:\n{result.stdout}\n"
        f"STDERR:\n{result.stderr}"
    )

    assert "Machine:" in result.stdout
    assert "ARM" in result.stdout
    assert "ELF architecture verified" in result.stdout
    assert "Firmware artifacts verified" in result.stdout
