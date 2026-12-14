# Chapter 1: First node (Python version; exact same concepts as C++)
# Goal: write a node that prints "hello 1", "hello 2", ... once per second.
#
# First, learn three terms:
#   node  : the basic unit of a ROS 2 program. Each node has a name, visible via `ros2 node list` when running.
#   timer : calls a function you specify at a fixed interval. A function called when an event happens is a callback.
#   spin  : starts waiting for events (timer fires, message arrives, ...) and calls the matching callback.
#           Without spin, callbacks will never be called.

import rclpy
from rclpy.node import Node


# Your own node is a class that inherits from Node
class Hello(Node):
    def __init__(self):
        super().__init__('hello')  # node name; `ros2 node list` will show /hello
        self.get_logger().info('node started')  # this node's logger, used to print messages
        self.count = 0

        self.create_timer(1.0, self.on_timer)

    # Called every time the timer fires
    def on_timer(self):
        self.count += 1
        self.get_logger().info(f'hello {self.count}')


def main():
    rclpy.init()           # 1. initialize ROS 2; every node program must do this first
    node = Hello()         # 2. create the node (runs __init__ above)
    try:
        rclpy.spin(node)   # 3. wait for events and call callbacks until Ctrl+C
    except KeyboardInterrupt:
        pass               # pressing Ctrl+C jumps here for a clean exit
    node.destroy_node()    # 4. clean up
    rclpy.try_shutdown()
