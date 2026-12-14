# Chapter 3: Service, client (the side that asks)
# Goal: ask the 'add_two_ints' service to compute 3 + 7, print the answer, and exit.
#
#   client: the object a node uses to send requests and receive responses.
#   future: after sending a request, the answer does not come back right away. You first get a future,
#           like a claim ticket to pick up the answer later; once it arrives, use it to get the response.
#
# This node exits after one request, so we do not need rclpy.spin forever: just spin until the answer arrives.
# It also has no callbacks, so there is no need to write a custom class; just create a Node directly.

import rclpy
from example_interfaces.srv import AddTwoInts
from rclpy.node import Node


def main():
    rclpy.init()
    node = Node('add_two_ints_client')
    try:
        client = node.create_client(AddTwoInts, 'add_two_ints')
        while not client.wait_for_service(timeout_sec=1.0):
            node.get_logger().info('waiting for service...')

        request = AddTwoInts.Request()
        request.a = 3
        request.b = 7
        future = client.call_async(request)
        rclpy.spin_until_future_complete(node, future)
        response = future.result()
        node.get_logger().info(f'3 + 7 = {response.sum}')
    except KeyboardInterrupt:  # exit cleanly without a traceback if Ctrl+C is pressed while waiting for the server
        pass
    node.destroy_node()
    rclpy.try_shutdown()
