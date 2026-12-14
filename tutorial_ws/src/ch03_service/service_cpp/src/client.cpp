// Chapter 3: Service, client (the side that asks)
// Goal: ask the "add_two_ints" service to compute 3 + 7, print the answer, and exit.
//
//   client: the object a node uses to send requests and receive responses.
//   future: after sending a request, the answer does not come back right away. You first get a future,
//           like a claim ticket to pick up the answer later; once it arrives, use it to get the response.
//
// This node exits after one request, so we do not need rclcpp::spin forever: just spin until the answer arrives.
// It also has no callbacks, so there is no need to write a custom class; just create an rclcpp::Node directly.

#include <chrono>
#include <memory>

#include "example_interfaces/srv/add_two_ints.hpp"
#include "rclcpp/rclcpp.hpp"

using AddTwoInts = example_interfaces::srv::AddTwoInts;
using namespace std::chrono_literals;

int main(int argc, char ** argv)
{
  rclcpp::init(argc, argv);
  auto node = rclcpp::Node::make_shared("add_two_ints_client");

  // TODO 1: create a client with the same type and name as the server, then wait for the server to appear.
  //   auto client = node->create_client<type>("service_name");
  //   If the server is not running yet, nobody will answer the request, so wait for it first:
  //   while (!client->wait_for_service(1s)) {
  //     RCLCPP_INFO(node->get_logger(), "waiting for service...");
  //   }

  // TODO 2: create a request with a = 3 and b = 7, send it, wait for the answer, and print it.
  //   auto request = std::make_shared<AddTwoInts::Request>();
  //   request->a = 3;
  //   request->b = 7;
  //   auto future = client->async_send_request(request);  // send the request and get a future
  //   rclcpp::spin_until_future_complete(node, future);    // spin until the answer arrives
  //   auto response = future.get();                        // get the response from the future
  //   Finally, use RCLCPP_INFO to print "3 + 7 = <response->sum>" (use %ld as the format specifier)

  rclcpp::shutdown();
  return 0;
}
