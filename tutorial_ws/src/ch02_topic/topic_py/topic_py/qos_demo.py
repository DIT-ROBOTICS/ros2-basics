import sys

import rclpy
from rclpy.node import Node
from rclpy.qos import DurabilityPolicy, QoSProfile, ReliabilityPolicy
from std_msgs.msg import String

# "Latched": late-joining subscribers still receive the last message
LATCHED = QoSProfile(depth=1,
                     reliability=ReliabilityPolicy.RELIABLE,
                     durability=DurabilityPolicy.TRANSIENT_LOCAL)


class MapPublisher(Node):
    def __init__(self):
        super().__init__('map_publisher')
        self.pub = self.create_publisher(String, 'map_name', LATCHED)
        self.pub.publish(String(data='warehouse'))   # publish only once
        self.get_logger().info('published the map once')


class MapListener(Node):
    def __init__(self, qos):
        super().__init__('map_listener')
        self.create_subscription(String, 'map_name', self.on_map, qos)

    def on_map(self, msg):
        self.get_logger().info(f'got map: {msg.data}')


def main():
    rclpy.init()
    mode = sys.argv[1]
    if mode == 'pub':
        node = MapPublisher()
    elif mode == 'sub_default':
        node = MapListener(10)        # default: VOLATILE, misses earlier messages
    else:
        node = MapListener(LATCHED)   # TRANSIENT_LOCAL, receives earlier messages
    rclpy.spin(node)


if __name__ == '__main__':
    main()
