# Chapter 3: Service, server (the side that answers)
# Goal: provide a service named 'add_two_ints' that receives two integers a and b and returns their sum.
#
#   service : request-response communication. A client sends a request, and the server returns a response.
#             A topic streams data to anyone listening; a service only answers when asked, and only to the caller.
#   server  : the node that provides a service.
#   service type: defines the fields in the request and response. Here we use example_interfaces/srv/AddTwoInts:
#               int64 a
#               int64 b
#               ---        <- request above, response below
#               int64 sum
#             Inspect it with `ros2 interface show example_interfaces/srv/AddTwoInts`.
#
# Writing node and spin is the same as in Chapter 1.

import rclpy
from example_interfaces.srv import AddTwoInts  # service type; same import rule as messages
from rclpy.node import Node


class Server(Node):
    def __init__(self):
        super().__init__('add_two_ints_server')

        self.service = self.create_service(AddTwoInts, 'add_two_ints', self.on_request)

        self.get_logger().info('ready')

    # Called by spin for each incoming request.
    # Fill in the answer in response and return it; it will be sent back to the client.
    def on_request(self, request, response):
        response.sum = request.a + request.b
        self.get_logger().info(f'{request.a} + {request.b} = {response.sum}')
        return response


def main():
    rclpy.init()
    node = Server()
    try:
        rclpy.spin(node)  # keep waiting for requests until Ctrl+C
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.try_shutdown()
