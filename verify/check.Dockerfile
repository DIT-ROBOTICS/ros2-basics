# The image check_tutorial_ws.sh runs in: the official Humble base image plus the packages
# the chapters use beyond it (students' osrf/ros:humble-desktop already has these).
#   ch03: example_interfaces (AddTwoInts), turtlesim
FROM ros:humble-ros-base-jammy
RUN apt-get update && apt-get install -y --no-install-recommends \
      ros-humble-example-interfaces ros-humble-turtlesim \
    && rm -rf /var/lib/apt/lists/*
