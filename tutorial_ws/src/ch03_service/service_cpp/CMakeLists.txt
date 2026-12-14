cmake_minimum_required(VERSION 3.8)
project(service_cpp)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(example_interfaces REQUIRED)

add_executable(server src/server.cpp)
ament_target_dependencies(server rclcpp example_interfaces)

add_executable(client src/client.cpp)
ament_target_dependencies(client rclcpp example_interfaces)

add_executable(slow_server src/slow_server.cpp)
ament_target_dependencies(slow_server rclcpp example_interfaces)

add_executable(blocking_client src/blocking_client.cpp)
ament_target_dependencies(blocking_client rclcpp example_interfaces)

add_executable(async_client src/async_client.cpp)
ament_target_dependencies(async_client rclcpp example_interfaces)

add_executable(groups_client src/groups_client.cpp)
ament_target_dependencies(groups_client rclcpp example_interfaces)

install(TARGETS server client slow_server blocking_client async_client groups_client DESTINATION lib/${PROJECT_NAME})

ament_package()
