# Chapter 2: Topic, listener (receiver)
# Goal: subscribe to 'test_topic' and print "I heard: ..." for each message received.
#
#   subscription: the object a node uses to receive messages. You give it a callback when creating it;
#                 each time a message arrives, spin calls the callback and passes the message in.
#
# This node has no timer: when it runs depends entirely on when messages arrive.
# Besides timers, spin also handles incoming messages.

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class Listener(Node):
    def __init__(self):
        super().__init__('listener')

        self.subscription = self.create_subscription(String, 'test_topic', self.on_message, 10)

    # Called by spin for each received message, with msg as the message
    def on_message(self, msg):
        self.get_logger().info(f'I heard: {msg.data}')


def main():
    rclpy.init()
    node = Listener()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.try_shutdown()
