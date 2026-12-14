# Chapter 2: Topic

Goal: first meet topics and messages, then write a pair of nodes: the talker sends `hello N` on the topic `test_topic` every 0.5 seconds, and the listener prints what it receives.

## What a topic is

A **topic** is the most common way for nodes to talk, like a named broadcast channel:

- A **publisher** sends data to the topic. This is called **publishing**.
- A **subscriber** **subscribes** to the topic and receives each new piece of data on it.
- Each piece of data on a topic is a **message**.

![Topic: publishers send messages to a topic, and every subscriber receives them](assets/ch02/topic.gif)

<small>Image: ROS 2 documentation, [Understanding topics](https://docs.ros.org/en/humble/Tutorials/Beginner-CLI-Tools/Understanding-ROS2-Topics/Understanding-ROS2-Topics.html)</small>

- A topic can have many subscribers, and each one receives the same messages.
- It can have many publishers too, but usually a topic has one, so it's clear where the data comes from.
- A publisher doesn't know who is listening and doesn't wait for an answer; it just keeps sending. This suits continuous data, such as sensor readings or the robot's position.

## Common messages

Each topic has a fixed **message type**, which sets the fields in each message. The publisher and the subscriber must use the same type.

A type's name is written `package/msg/Name`. `ros2 interface show` lists its fields:

```bash
ros2 interface show geometry_msgs/msg/Point
```

```
# This contains the position of a point in free space
float64 x
float64 y
float64 z
```

Each line is "field type, field name"; lines starting with `#` are comments. Common types:

| Type | Fields | Used for |
|---|---|---|
| `std_msgs/msg/String` | `string data` | A piece of text. This chapter uses it |
| `std_msgs/msg/Int32`, `Float64`, ... | `data` | A number |
| `geometry_msgs/msg/Point` | `x`, `y`, `z` | A position |
| `geometry_msgs/msg/Twist` | `linear`, `angular` (each with `x`, `y`, `z`) | Speed and turning speed, for example to drive a base |
| `geometry_msgs/msg/Quaternion` | `x`, `y`, `z`, `w` | An orientation (a quaternion); chapter 6, TF, uses it |

??? example "Twist's fields, and filling one in code"

    ```bash
    ros2 interface show geometry_msgs/msg/Twist
    ```

    ```
    # This expresses velocity in free space broken into its linear and angular parts.

    Vector3  linear
    	float64 x
    	float64 y
    	float64 z
    Vector3  angular
    	float64 x
    	float64 y
    	float64 z
    ```

    A field can hold another message: `linear` is a `Vector3`, which holds `x`, `y` and `z`.

    Drive forward at speed 1 while turning counterclockwise at 1:

    === "C++"

        ```cpp
        geometry_msgs::msg::Twist vel;  // fields you don't set are 0
        vel.linear.x = 1.0;
        vel.angular.z = 1.0;
        ```

    === "Python"

        ```python
        vel = Twist()  # fields you don't set are 0
        vel.linear.x = 1.0
        vel.angular.z = 1.0
        ```

        In Python, write `1.0`, not `1`: an integer in a `float64` field fails with `AssertionError: The 'x' field must be of type 'float'`.

    ROS 2's axes ([REP 103](https://www.ros.org/reps/rep-0103.html)): x points forward, y left, z up; counterclockwise rotation is positive.

## Write your own talker and listener

| File | What you do |
|---|---|
| `src/ch02_topic/topic_cpp/src/talker.cpp` | `TODO 1`: create a publisher. `TODO 2`: create a message and publish it |
| `src/ch02_topic/topic_cpp/src/listener.cpp` | `TODO 1`: create a subscription. `TODO 2`: print what arrives in the callback |
| `src/ch02_topic/topic_py/topic_py/talker.py`, `listener.py` | The same, in Python |

The node, timer and spin are already written, the same way as in chapter 1.

### The code

Open the files and follow the comment above each `TODO`. Each comment tells you the words and the call you need.

??? example "What the files look like at the start"

    === "C++"

        ```cpp title="topic_cpp/src/talker.cpp"
        --8<-- "tutorial_ws/src/ch02_topic/topic_cpp/src/talker.cpp"
        ```

        ```cpp title="topic_cpp/src/listener.cpp"
        --8<-- "tutorial_ws/src/ch02_topic/topic_cpp/src/listener.cpp"
        ```

    === "Python"

        ```python title="topic_py/topic_py/talker.py"
        --8<-- "tutorial_ws/src/ch02_topic/topic_py/topic_py/talker.py"
        ```

        ```python title="topic_py/topic_py/listener.py"
        --8<-- "tutorial_ws/src/ch02_topic/topic_py/topic_py/listener.py"
        ```

### Build and run

```bash
cd ~/tutorial_ws
colcon build --symlink-install --packages-select topic_cpp topic_py
source install/setup.bash
```

Open two terminals (run `source install/setup.bash` in both):

| Terminal 1 | Terminal 2 |
|---|---|
| `ros2 run topic_cpp talker` | `ros2 run topic_cpp listener` |

Terminal 2 should show (timestamps left out):

```
[INFO] [listener]: I heard: hello 1
[INFO] [listener]: I heard: hello 2
[INFO] [listener]: I heard: hello 3
```

If the talker runs for a while before you start the listener, the first line won't be `hello 1`: the listener only gets the messages sent after it subscribed.

## Look at topics from the terminal

You can look at topics and send messages from the terminal, with no code. This is used all the time for debugging.

| Command | What it does |
|---|---|
| `ros2 topic list` | Lists all topics (`-t` adds their types) |
| `ros2 topic echo <topic>` | Prints the messages on a topic |
| `ros2 topic info <topic>` | The type, and how many publishers and subscribers |
| `ros2 topic hz <topic>` | How many messages arrive per second |
| `ros2 topic pub <topic> <type> "<content>"` | Sends a message from the terminal |

Run the talker in one terminal (`ros2 run topic_cpp talker`), then try these in another (remember `source install/setup.bash`). All outputs below are real, taken while the talker ran.

```bash
ros2 topic list -t
```

```
/parameter_events [rcl_interfaces/msg/ParameterEvent]
/rosout [rcl_interfaces/msg/Log]
/test_topic [std_msgs/msg/String]
```

`/parameter_events` and `/rosout` are topics ROS 2 uses itself; you'll always see them.

```bash
ros2 topic echo /test_topic
```

```
data: hello 10
---
data: hello 11
---
data: hello 12
---
```

`---` separates the messages. Press Ctrl+C to stop.

```bash
ros2 topic info /test_topic
```

```
Type: std_msgs/msg/String
Publisher count: 1
Subscription count: 0
```

```bash
ros2 topic hz /test_topic
```

```
average rate: 2.000
	min: 0.500s max: 0.500s std dev: 0.00013s window: 4
```

The talker sends every 0.5 seconds, so that's 2 messages per second.

Now switch to the listener: stop the talker, run the listener (`ros2 run topic_cpp listener`), and send it a message from another terminal:

```bash
ros2 topic pub --once /test_topic std_msgs/msg/String "{data: 'hi from terminal'}"
```

The listener prints:

```
[INFO] [listener]: I heard: hi from terminal
```

- `"{data: 'hi from terminal'}"` is the message content: `field: value`, inside braces and quotes.
- `--once` sends it once. Without it, it sends once a second until Ctrl+C; `--rate 5` makes it 5 times a second.

## QoS

**QoS** (Quality of Service) is a set of rules that controls how messages are delivered between a publisher and a subscriber. Every publisher and subscriber has its own QoS settings.

The two settings you will use most often are **Reliability** and **Durability**:

| Setting | Option | Meaning |
|---|---|---|
| Reliability | `RELIABLE` | Resends lost messages so every one arrives (default) |
| | `BEST_EFFORT` | Drops lost messages without resending; good for high-rate sensor data |
| Durability | `VOLATILE` | Subscribers only get messages sent after they subscribe (default) |
| | `TRANSIENT_LOCAL` | The publisher keeps the last few messages so late-joining subscribers still get them |

When you wrote `create_publisher(..., 10)` and `create_subscription(..., 10)` earlier, the `10` was a default QoS profile: `RELIABLE` plus `VOLATILE`, with a queue size of 10 (`rclcpp::QoS(10)` in C++).

If a publisher and a subscriber have incompatible QoS settings, **the subscriber receives nothing at all**. The program does not raise an error; it only logs a warning:

- The subscriber asks for `RELIABLE`, but the publisher offers `BEST_EFFORT` -> nothing arrives.
- The subscriber asks for `TRANSIENT_LOCAL`, but the publisher offers `VOLATILE` -> nothing arrives.

### Latched topics: data sent only once

Data such as a map or a configuration is usually published only once. With the default `VOLATILE` setting, any subscriber that starts after the publisher will never see it.

A topic that sends once and still delivers the last message to late-joining subscribers is often called a **latched topic**. Set Durability to `TRANSIENT_LOCAL` on both sides:

=== "C++"

    ```cpp
    rclcpp::QoS(1).reliable().transient_local()
    ```

=== "Python"

    ```python
    QoSProfile(
        depth=1,
        reliability=ReliabilityPolicy.RELIABLE,
        durability=DurabilityPolicy.TRANSIENT_LOCAL,
    )
    ```

A ready-made demo program `qos_demo` is already in the package, so you don't need to write it; just run it to see the difference. It has three modes: `pub` publishes a map name once, `sub_default` subscribes with the default QoS, and `sub_latched` subscribes with the latched QoS.

??? example "qos_demo code"

    === "C++"

        ```cpp title="topic_cpp/src/qos_demo.cpp"
        --8<-- "tutorial_ws/src/ch02_topic/topic_cpp/src/qos_demo.cpp"
        ```

    === "Python"

        ```python title="topic_py/topic_py/qos_demo.py"
        --8<-- "tutorial_ws/src/ch02_topic/topic_py/topic_py/qos_demo.py"
        ```

Open two terminals (run `source install/setup.bash` in both).

1. **Terminal 1**: start the publisher first (it sends once, then stays running):

    === "C++"

        ```bash
        ros2 run topic_cpp qos_demo pub
        ```

    === "Python"

        ```bash
        ros2 run topic_py qos_demo pub
        ```

2. **Terminal 2**: subscribe with the default QoS; nothing arrives (press Ctrl+C to stop):

    === "C++"

        ```bash
        ros2 run topic_cpp qos_demo sub_default
        ```

    === "Python"

        ```bash
        ros2 run topic_py qos_demo sub_default
        ```

3. **Terminal 2**: subscribe with the latched QoS instead; the earlier message arrives right away:

    === "C++"

        ```bash
        ros2 run topic_cpp qos_demo sub_latched
        ```

    === "Python"

        ```bash
        ros2 run topic_py qos_demo sub_latched
        ```

    Terminal 2 prints (timestamp left out):

    ```
    [INFO] [map_listener]: got map: warehouse
    ```

### Check a topic's QoS

Adding `-v` (verbose) to `ros2 topic info` prints the QoS of every publisher and subscriber:

```bash
ros2 topic info -v /map_name
```

```
Type: std_msgs/msg/String

Publisher count: 1

Node name: map_publisher
Node namespace: /
Topic type: std_msgs/msg/String
Endpoint type: PUBLISHER
GID: 01.0f.70.b7.b8.01.af.7d.00.00.00.00.00.00.12.03.00.00.00.00.00.00.00.00
QoS profile:
  Reliability: RELIABLE
  History (Depth): UNKNOWN
  Durability: TRANSIENT_LOCAL
  Lifespan: Infinite
  Deadline: Infinite
  Liveliness: AUTOMATIC
  Liveliness lease duration: Infinite

Subscription count: 0
```

When using `ros2 topic echo` on a latched topic, pass matching QoS flags so it can receive the message that was already sent:

```bash
ros2 topic echo --once --qos-durability transient_local --qos-reliability reliable /map_name
```

```
data: warehouse
---
```

Whenever the topic name is spelled right but nothing arrives, check `ros2 topic info -v` first to compare both sides' QoS.

## Try it

1. Pair the C++ talker with the Python listener (`ros2 run topic_py listener`). Does it receive anything?
   Yes: a topic only cares about the name and the message type, not which language the node is written in.
2. Change the listener's topic name to `test_topik`, rebuild and run. Do you get an error message?
   No. The program runs normally and just receives nothing. When that happens, check with `ros2 topic list` that both sides use the same name.

## Solution

Try it yourself first, and look only when you're stuck.

??? success "Solution"

    === "C++"

        ```cpp title="topic_cpp/src/talker.cpp"
        --8<-- "tutorial_ws_solution/src/ch02_topic/topic_cpp/src/talker.cpp"
        ```

        ```cpp title="topic_cpp/src/listener.cpp"
        --8<-- "tutorial_ws_solution/src/ch02_topic/topic_cpp/src/listener.cpp"
        ```

    === "Python"

        ```python title="topic_py/topic_py/talker.py"
        --8<-- "tutorial_ws_solution/src/ch02_topic/topic_py/topic_py/talker.py"
        ```

        ```python title="topic_py/topic_py/listener.py"
        --8<-- "tutorial_ws_solution/src/ch02_topic/topic_py/topic_py/listener.py"
        ```
