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
        # TODO 1: create a client with the same type and name as the server, then wait for the server to appear.
        #   client = node.create_client(type, 'service_name')
        #   If the server is not running yet, nobody will answer the request, so wait for it first:
        #   while not client.wait_for_service(timeout_sec=1.0):
        #       node.get_logger().info('waiting for service...')

        # TODO 2: create a request with a = 3 and b = 7, send it, wait for the answer, and print it.
        #   request = AddTwoInts.Request()
        #   request.a = 3
        #   request.b = 7
        #   future = client.call_async(request)          # send the request and get a future
        #   rclpy.spin_until_future_complete(node, future)  # spin until the answer arrives
        #   response = future.result()                   # get the response from the future
        #   Finally, use node.get_logger().info(...) to print '3 + 7 = <response.sum>'
        pass
    except KeyboardInterrupt:  # exit cleanly without a traceback if Ctrl+C is pressed while waiting for the server
        pass
    node.destroy_node()
    rclpy.try_shutdown()
