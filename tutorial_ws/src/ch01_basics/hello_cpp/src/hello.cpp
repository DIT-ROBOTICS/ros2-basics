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

    // TODO 1: create a timer that fires every 1 second and calls on_timer().
    //   timer_ = create_wall_timer(period, callback);
    //   - write 1s for the period
    //   - write the callback as a lambda: [this]() { on_timer(); }
    //   - make sure to store it in timer_: if the timer object is destroyed, the timer stops
  }

private:
  // Called every time the timer fires
  void on_timer()
  {
    // TODO 2: increment count_ by 1, then use RCLCPP_INFO to print "hello N" (where N is count_).
    //   The format specifier for an integer is %d, just like printf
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
