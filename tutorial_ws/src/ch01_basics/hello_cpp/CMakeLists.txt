# This file tells colcon how to build this package. Part 2 of this chapter explains it line by line; no need to edit it now.
cmake_minimum_required(VERSION 3.8)
project(hello_cpp)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)

add_executable(hello src/hello.cpp)
ament_target_dependencies(hello rclcpp)

install(TARGETS hello DESTINATION lib/${PROJECT_NAME})

ament_package()
