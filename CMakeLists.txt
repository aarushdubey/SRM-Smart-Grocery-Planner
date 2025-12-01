cmake_minimum_required(VERSION 3.14)
project(SRMGroceryPlanner)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Include directories
include_directories(${CMAKE_CURRENT_SOURCE_DIR})
include_directories(/opt/homebrew/include) # For Asio

# Download crow_all.h if not present
if(NOT EXISTS "${CMAKE_CURRENT_SOURCE_DIR}/crow_all.h")
    message(STATUS "Downloading crow_all.h...")
    file(DOWNLOAD 
        "https://github.com/CrowCpp/Crow/releases/download/v1.2.0/crow_all.h"
        "${CMAKE_CURRENT_SOURCE_DIR}/crow_all.h"
        SHOW_PROGRESS
    )
endif()

# Create executable
add_executable(srm_grocery_planner main.cpp)

# Link libraries
# Crow needs pthread
target_link_libraries(srm_grocery_planner pthread)

# Copy templates and static folders to build directory for execution
add_custom_command(TARGET srm_grocery_planner POST_BUILD
    COMMAND ${CMAKE_COMMAND} -E copy_directory
        ${CMAKE_CURRENT_SOURCE_DIR}/templates
        ${CMAKE_CURRENT_BINARY_DIR}/templates)

add_custom_command(TARGET srm_grocery_planner POST_BUILD
    COMMAND ${CMAKE_COMMAND} -E copy_directory
        ${CMAKE_CURRENT_SOURCE_DIR}/static
        ${CMAKE_CURRENT_BINARY_DIR}/static)
