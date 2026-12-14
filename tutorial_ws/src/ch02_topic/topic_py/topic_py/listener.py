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

        # TODO 1: create a subscription with the same type and topic name as talker, and queue size 10.
        #   self.subscription = self.create_subscription(type, 'topic_name', callback, queue_size)
        #   Pass self.on_message (without parentheses) as the callback. Note that callback comes before queue_size.
        #   A typo in the topic name will not raise an error; you just will not receive anything.

    # Called by spin for each received message, with msg as the message
    def on_message(self, msg):
        # TODO 2: print "I heard: <contents of msg.data>".
        pass


def main():
    rclpy.init()
    node = Listener()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.try_shutdown()
