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
    // TODO 1: create a subscription with the same type and topic name as talker, and queue size 10.
    //   subscription_ = create_subscription<type>("topic_name", queue_size, callback);
    //   Write the callback as a lambda whose parameter is the received message:
    //     [this](const std_msgs::msg::String & msg) { on_message(msg); }
    //   A typo in the topic name will not raise an error; you just will not receive anything.
  }

private:
  void on_message(const std_msgs::msg::String & msg)
  {
    // TODO 2: use RCLCPP_INFO to print "I heard: <contents of msg.data>".
    (void)msg;  // remove this line after finishing TODO 2 (it only silences the unused variable warning)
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
