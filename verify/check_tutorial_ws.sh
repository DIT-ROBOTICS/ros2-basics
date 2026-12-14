#!/usr/bin/env bash
# Check tutorial_ws in a clean ROS 2 Humble container: the official image plus the packages in
# check.Dockerfile (built on first run; set IMAGE to use another image).
#
#   ./check_tutorial_ws.sh skeleton   build the skeleton as students get it; every node must start
#   ./check_tutorial_ws.sh solution   copy tutorial_ws_solution over it; build and run each chapter
#
# Works in a temporary copy, so the repo is never touched. Runs as your user (no root-owned files).
set -euo pipefail
mode=${1:?usage: $0 skeleton|solution}
here=$(cd "$(dirname "$0")" && pwd)
image=${IMAGE:-}
if [ -z "$image" ]; then
  image=dit-ros2-check:humble
  docker build -q -t "$image" -f "$here/check.Dockerfile" "$here" > /dev/null
fi
ws=$(mktemp -d)
trap 'rm -rf "$ws"' EXIT
cp -r "$here/../tutorial_ws/." "$ws/"
[ "$mode" = solution ] && cp -r "$here/../tutorial_ws_solution/src/." "$ws/src/"

docker run --rm --user "$(id -u):$(id -g)" -e HOME=/tmp -e MODE="$mode" \
  -v "$ws":/ws -w /ws "$image" bash -c '
source /opt/ros/humble/setup.bash
colcon build --symlink-install --event-handlers console_direct- 2>&1 | grep -E "warning|error|Summary|stderr" || true
source install/setup.bash

run() {  # run <seconds> <package> <executable>: start it, stop it with Ctrl+C after <seconds>
  echo "\$ ros2 run $2 $3"
  timeout -s INT "$1" ros2 run "$2" "$3" 2>&1 | sed -E "s/\[[0-9]+\.[0-9]+\] //"
}

if [ "$MODE" = skeleton ]; then
  for e in "hello_cpp hello" "hello_py hello" "topic_cpp talker" "topic_cpp listener" \
           "topic_py talker" "topic_py listener" "service_cpp server" "service_cpp client" \
           "service_py server" "service_py client"; do run 3 $e; done
  exit 0
fi

echo "=== ch01 part 1"
run 4.5 hello_cpp hello
run 4.5 hello_py hello
echo "=== ch01 part 2"
run 3.5 my_hello_cpp hello
run 3.5 my_hello_py hello
echo "=== ch02: C++ talker -> Python listener, then Python talker -> C++ listener"
(timeout -s INT 5 ros2 run topic_cpp talker > /tmp/talker.log 2>&1 &)
run 5 topic_py listener
(timeout -s INT 5 ros2 run topic_py talker > /tmp/talker.log 2>&1 &)
run 5 topic_cpp listener
sleep 1
echo "\$ ros2 topic list / info while a talker runs"
(timeout -s INT 6 ros2 run topic_cpp talker > /dev/null 2>&1 &)
sleep 3
ros2 topic list
ros2 topic info /test_topic
sleep 4

echo "=== ch03: C++ server + C++ client, then Python server + Python client"
for lang in cpp py; do
  (timeout -s INT 6 ros2 run service_$lang server > /tmp/server.log 2>&1 &)
  sleep 2
  run 4 service_$lang client
  sleep 4.5
  echo "\$ (server output)"; sed -E "s/\[[0-9]+\.[0-9]+\] //" /tmp/server.log
done
echo "=== ch03: C++ client started before the Python server"
(sleep 2.5; timeout -s INT 4 ros2 run service_py server > /dev/null 2>&1) &
run 5 service_cpp client
wait
echo "=== ch03: ros2 service list / type / call while the C++ server runs"
(timeout -s INT 9 ros2 run service_cpp server > /dev/null 2>&1 &)
sleep 2
echo "\$ ros2 service list"; ros2 service list
echo "\$ ros2 service type /add_two_ints"; ros2 service type /add_two_ints
echo "\$ ros2 service call /add_two_ints example_interfaces/srv/AddTwoInts \"{a: 1, b: 2}\""
ros2 service call /add_two_ints example_interfaces/srv/AddTwoInts "{a: 1, b: 2}"
sleep 6
'
