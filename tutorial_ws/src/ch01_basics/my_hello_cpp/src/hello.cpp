// Chapter 1: First node
// Goal: write a node that prints "hello 1", "hello 2", ... once per second.
//
// First, learn three terms:
//   node  : the basic unit of a ROS 2 program. Each node has a name, visible via `ros2 node list` when running.
//   timer : calls a function you specify at a fixed interval. A function called when an event happens is a callback.
//   spin  : starts waiting for events (timer fires, message arrives, ...) and calls the matching callback.
//           Without spin, callbacks will never be called.

#include <chrono>
#include <memory>

#include "rclcpp/rclcpp.hpp"

using namespace std::chrono_literals;  // lets you write durations like 1s and 500ms

// Your own node is a class that inherits from rclcpp::Node
class Hello : public rclcpp::Node
{
public:
  Hello()
  : Node("hello")  // node name; `ros2 node list` will show /hello
  {
    // get_logger() gets this node's logger; RCLCPP_INFO works just like printf
    RCLCPP_INFO(get_logger(), "node started");

    timer_ = create_wall_timer(1s, [this]() { on_timer(); });
  }

private:
  // Called every time the timer fires
  void on_timer()
  {
    count_++;
    RCLCPP_INFO(get_logger(), "hello %d", count_);
  }

  rclcpp::TimerBase::SharedPtr timer_;
  int count_ = 0;
};

int main(int argc, char ** argv)
{
  rclcpp::init(argc, argv);               // 1. initialize ROS 2; every node program must do this first
  auto node = std::make_shared<Hello>();  // 2. create the node (runs the constructor above)
  rclcpp::spin(node);                     // 3. wait for events and call callbacks until Ctrl+C
  rclcpp::shutdown();                     // 4. clean up
  return 0;
}
