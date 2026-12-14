#include <chrono>
#include <memory>

#include "example_interfaces/srv/add_two_ints.hpp"
#include "rclcpp/rclcpp.hpp"

using namespace std::chrono_literals;
using AddTwoInts = example_interfaces::srv::AddTwoInts;

class GroupsClient : public rclcpp::Node
{
public:
  GroupsClient()
  : Node("groups_client")
  {
    // Store each group as a member variable: the node only keeps a weak_ptr, so a local
    // variable would be freed when the constructor ends and its timers/clients would never run
    timer_group_ = create_callback_group(rclcpp::CallbackGroupType::MutuallyExclusive);
    client_group_ = create_callback_group(rclcpp::CallbackGroupType::MutuallyExclusive);
    heartbeat_group_ = create_callback_group(rclcpp::CallbackGroupType::MutuallyExclusive);
    client_ = create_client<AddTwoInts>(
      "add_two_ints", rmw_qos_profile_services_default, client_group_);
    ask_timer_ = create_wall_timer(3s, [this]() {ask();}, timer_group_);
    heartbeat_timer_ = create_wall_timer(
      500ms, [this]() {RCLCPP_INFO(get_logger(), "heartbeat");}, heartbeat_group_);
  }

private:
  void ask()
  {
    if (!client_->service_is_ready()) {
      return;
    }
    RCLCPP_INFO(get_logger(), "calling...");
    auto request = std::make_shared<AddTwoInts::Request>();
    request->a = 1;
    request->b = 2;
    auto future = client_->async_send_request(request);
    // Waiting for the response in a callback works now: another thread handles the response
    // (client_group), and heartbeat keeps running in a third group.
    // Check rclcpp::ok() every 0.1s so the wait stops on Ctrl+C and the program can exit
    while (rclcpp::ok() && future.wait_for(100ms) != std::future_status::ready) {
    }
    if (rclcpp::ok()) {
      RCLCPP_INFO(get_logger(), "result: %ld", future.get()->sum);
    }
  }

  rclcpp::CallbackGroup::SharedPtr timer_group_;
  rclcpp::CallbackGroup::SharedPtr client_group_;
  rclcpp::CallbackGroup::SharedPtr heartbeat_group_;
  rclcpp::Client<AddTwoInts>::SharedPtr client_;
  rclcpp::TimerBase::SharedPtr ask_timer_;
  rclcpp::TimerBase::SharedPtr heartbeat_timer_;
};

int main(int argc, char ** argv)
{
  rclcpp::init(argc, argv);
  auto node = std::make_shared<GroupsClient>();
  rclcpp::executors::MultiThreadedExecutor executor;
  executor.add_node(node);
  executor.spin();
  rclcpp::shutdown();
  return 0;
}
