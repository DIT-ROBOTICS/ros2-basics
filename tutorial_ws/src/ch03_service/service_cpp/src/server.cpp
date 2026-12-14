// Chapter 3: Service, server (the side that answers)
// Goal: provide a service named "add_two_ints" that receives two integers a and b and returns their sum.
//
//   service : request-response communication. A client sends a request, and the server returns a response.
//             A topic streams data to anyone listening; a service only answers when asked, and only to the caller.
//   server  : the node that provides a service.
//   service type: defines the fields in the request and response. Here we use example_interfaces/srv/AddTwoInts:
//               int64 a
//               int64 b
//               ---        <- request above, response below
//               int64 sum
//             Inspect it with `ros2 interface show example_interfaces/srv/AddTwoInts`.
//
// Writing node and spin is the same as in Chapter 1.

#include <memory>

#include "example_interfaces/srv/add_two_ints.hpp"  // header for the service type; same naming rule as messages
#include "rclcpp/rclcpp.hpp"

using AddTwoInts = example_interfaces::srv::AddTwoInts;  // short alias for the long type name

class Server : public rclcpp::Node
{
public:
  Server()
  : Node("add_two_ints_server")
  {
    // TODO 1: create a service with type AddTwoInts and name "add_two_ints".
    //   service_ = create_service<type>("service_name", callback);
    //   Write the callback as a lambda taking the incoming request and the response to fill in:
    //     [this](const std::shared_ptr<AddTwoInts::Request> request,
    //            std::shared_ptr<AddTwoInts::Response> response) { on_request(request, response); }

    RCLCPP_INFO(get_logger(), "ready");
  }

private:
  // Called by spin for each incoming request.
  // Fill in the answer in response; when this function returns, it is sent back to the client automatically.
  void on_request(
    const std::shared_ptr<AddTwoInts::Request> request,
    std::shared_ptr<AddTwoInts::Response> response)
  {
    // TODO 2: put a + b into response, then use RCLCPP_INFO to print "a + b = sum".
    //   response->sum = request->a + request->b;
    //   int64 is int64_t in C++; use %ld to format it
    (void)request;   // remove these two lines after finishing TODO 2 (they only silence unused variable warnings)
    (void)response;
  }

  rclcpp::Service<AddTwoInts>::SharedPtr service_;
};

int main(int argc, char ** argv)
{
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<Server>());  // keep waiting for requests until Ctrl+C
  rclcpp::shutdown();
  return 0;
}
