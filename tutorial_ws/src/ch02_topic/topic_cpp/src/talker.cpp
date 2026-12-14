// Chapter 2: Topic, talker (sender)
// Goal: publish "hello N" on the topic "test_topic" every 0.5 seconds.
//
//   topic    : a named channel. A publisher sends messages into it,
//              and every node that subscribes to the same topic receives them.
//   message  : the data sent over a topic, with a fixed type. Here we use std_msgs/msg/String,
//              which has only one field: data (a string). Inspect it with `ros2 interface show std_msgs/msg/String`.
//   publisher: the object a node uses to send messages.
//
// Writing node, timer, and spin is the same as in Chapter 1.

#include <chrono>
#include <memory>
#include <string>

#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/string.hpp"  // header for the message type: std_msgs/msg/String -> std_msgs/msg/string.hpp

using namespace std::chrono_literals;

class Talker : public rclcpp::Node
{
public:
  Talker()
  : Node("talker")
  {
    // TODO 1: create a publisher with type std_msgs::msg::String, topic name "test_topic", and queue size 10.
    //   publisher_ = create_publisher<type>("topic_name", queue_size);
    //   queue_size: max number of messages to buffer if the network falls behind; older ones are dropped.

    timer_ = create_wall_timer(500ms, [this]() { on_timer(); });  // timer from Chapter 1
  }

private:
  void on_timer()
  {
    count_++;
    // TODO 2: create a message, fill in its content, and publish it.
    //   std_msgs::msg::String msg;
    //   msg.data = "hello " + std::to_string(count_);
    //   publisher_->publish(msg);
    //   Finally, use RCLCPP_INFO to log what was sent. Use .c_str() to pass std::string to %s.
  }

  rclcpp::Publisher<std_msgs::msg::String>::SharedPtr publisher_;
  rclcpp::TimerBase::SharedPtr timer_;
  int count_ = 0;
};

int main(int argc, char ** argv)
{
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<Talker>());
  rclcpp::shutdown();
  return 0;
}
