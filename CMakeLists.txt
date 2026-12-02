cmake_minimum_required(VERSION 3.16)

project(EmbeddedFirmware C)

set(CMAKE_C_STANDARD 11)
set(CMAKE_C_STANDARD_REQUIRED ON)

add_executable(firmware src/main.c)

# ARM Cortex-M4 target configuration
if(CMAKE_SYSTEM_PROCESSOR STREQUAL "arm")
    target_compile_options(firmware PRIVATE
        -mcpu=cortex-m4
        -mthumb
        -ffreestanding
    )

    target_link_options(firmware PRIVATE
        -mcpu=cortex-m4
        -mthumb
        -nostdlib
    )
endif()

# Generate raw binary from ARM ELF
add_custom_command(
    OUTPUT "${CMAKE_CURRENT_BINARY_DIR}/firmware.bin"
    COMMAND "${CMAKE_OBJCOPY}"
        -O binary
        "$<TARGET_FILE:firmware>"
        "${CMAKE_CURRENT_BINARY_DIR}/firmware.bin"
    DEPENDS firmware
    COMMENT "Generating ARM firmware BIN"
    VERBATIM
)

add_custom_target(firmware_bin ALL
    DEPENDS "${CMAKE_CURRENT_BINARY_DIR}/firmware.bin"
)
