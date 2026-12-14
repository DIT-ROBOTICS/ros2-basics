# Chapter 2: Topic, talker (sender)
# Goal: publish "hello N" on the topic "test_topic" every 0.5 seconds.
#
#   topic    : a named channel. A publisher sends messages into it,
#              and every node that subscribes to the same topic receives them.
#   message  : the data sent over a topic, with a fixed type. Here we use std_msgs/msg/String,
#              which has only one field: data (a string). Inspect it with `ros2 interface show std_msgs/msg/String`.
#   publisher: the object a node uses to send messages.
#
# Writing node, timer, and spin is the same as in Chapter 1.

import rclpy
from rclpy.node import Node
from std_msgs.msg import String  # message type: std_msgs/msg/String

class Talker(Node):
    def __init__(self):
        super().__init__('talker')
        self.count = 0

        self.publisher = self.create_publisher(String, 'test_topic', 10)

        self.create_timer(0.5, self.on_timer)  # timer from Chapter 1

    def on_timer(self):
        self.count += 1
        msg = String()
        msg.data = f'hello {self.count}'
        self.publisher.publish(msg)
        self.get_logger().info(f'sent: {msg.data}')

def main():
    rclpy.init()
    node = Talker()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.try_shutdown()
