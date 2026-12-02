# ARM Bare-Metal Cross Compilation Toolchain

set(CMAKE_SYSTEM_NAME Generic)
set(CMAKE_SYSTEM_PROCESSOR arm)

# Cross compiler
set(CMAKE_C_COMPILER arm-none-eabi-gcc)

# Binary utilities
set(CMAKE_AR arm-none-eabi-ar)
set(CMAKE_OBJCOPY arm-none-eabi-objcopy)
set(CMAKE_SIZE arm-none-eabi-size)

# Do not try to execute target binaries
set(CMAKE_TRY_COMPILE_TARGET_TYPE STATIC_LIBRARY)
