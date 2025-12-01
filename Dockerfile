# Use a lightweight Ubuntu image with GCC
FROM ubuntu:22.04

# Set environment variables to avoid interactive prompts
ENV DEBIAN_FRONTEND=noninteractive

# Update and install build tools and dependencies
# We need CMake, g++, and Boost (for Crow)
RUN apt-get update && apt-get install -y \
    build-essential \
    cmake \
    libboost-all-dev \
    libasio-dev \
    wget \
    && rm -rf /var/lib/apt/lists/*

# Set the working directory inside the container
WORKDIR /app

# Copy the source code to the container
COPY . .

# Create a build directory
RUN mkdir -p build

# Navigate to build directory
WORKDIR /app/build

# Run CMake to configure the project
# This will also download crow_all.h if it's missing
RUN cmake ..

# Build the application
RUN make

# Expose the port that the app runs on
EXPOSE 8080

# Command to run the application
CMD ["./srm_grocery_planner"]
