# ============================================================
# Stage 1: Builder
# ============================================================

FROM ubuntu:24.04 AS builder

ENV DEBIAN_FRONTEND=noninteractive

# Install build dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    gcc \
    gcc-arm-none-eabi=15:13.2.rel1-2 \
    binutils-arm-none-eabi \
    cmake \
    ninja-build \
    git \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /workspace

# Copy project files
COPY CMakeLists.txt .
COPY cmake/ ./cmake/
COPY src/ ./src/

# Configure ARM cross-compilation
RUN cmake -S . -B build-arm -G Ninja \
    -DCMAKE_TOOLCHAIN_FILE=cmake/arm-none-eabi-toolchain.cmake \
    -DCMAKE_BUILD_TYPE=Release

# Compile ARM firmware
RUN cmake --build build-arm

# ============================================================
# Stage 2: Final Artifact Image
# ============================================================

FROM ubuntu:24.04 AS final

WORKDIR /app

# Copy ARM firmware artifacts
COPY --from=builder /workspace/build-arm/firmware ./firmware
COPY --from=builder /workspace/build-arm/firmware.bin ./firmware.bin

# Keep container alive without attempting to execute ARM firmware
CMD ["sleep", "infinity"]
