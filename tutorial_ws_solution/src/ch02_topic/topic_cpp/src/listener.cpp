// Chapter 2: Topic, listener (receiver)
// Goal: subscribe to "test_topic" and print "I heard: ..." for each message received.
//
//   subscription: the object a node uses to receive messages. You give it a callback when creating it;
//                 each time a message arrives, spin calls the callback and passes the message in.
//
// This node has no timer: when it runs depends entirely on when messages arrive.
// Besides timers, spin also handles incoming messages.

#include <memory>

#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/string.hpp"

class Listener : public rclcpp::Node
{
public:
  Listener()
  : Node("listener")
  {
    subscription_ = create_subscription<std_msgs::msg::String>(
      "test_topic", 10,
      [this](const std_msgs::msg::String & msg) { on_message(msg); });
  }

private:
  void on_message(const std_msgs::msg::String & msg)
  {
    RCLCPP_INFO(get_logger(), "I heard: %s", msg.data.c_str());
  }

  rclcpp::Subscription<std_msgs::msg::String>::SharedPtr subscription_;
};

int main(int argc, char ** argv)
{
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<Listener>());
  rclcpp::shutdown();
  return 0;
}
