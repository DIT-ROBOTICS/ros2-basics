# Chapter 3: Service

Goal: get to know services with turtlesim first, then write a server and a client of your own: the client asks "what is 3 + 7?" and the server answers `10`.

## What a service is

A **service** is a question-and-answer exchange:

- A **client** sends a **request**.
- A **server** handles it and sends back a **response**.

![Service: the client sends a request, the server sends back a response](assets/ch03/service.gif)

<small>Image: ROS 2 documentation, [Understanding services](https://docs.ros.org/en/humble/Tutorials/Beginner-CLI-Tools/Understanding-ROS2-Services/Understanding-ROS2-Services.html)</small>

With last chapter's topics, a publisher keeps sending and anyone who wants can listen. A service answers only when asked, and the answer goes only to whoever asked.

| | topic | service |
|---|---|---|
| The two sides | publisher, subscriber | client, server |
| How data moves | one way, all the time | question and answer |
| On one name | many publishers, many subscribers | many clients, usually one server |
| Type | message (`.msg`) | service type (`.srv`) |
| Good for | continuous data: sensors, positions | things done once in a while: spawn a turtle, start a task |

A **service type** lists the fields of the request and of the response. The `---` in the middle separates them: the request above, the response below.

## Play with services in turtlesim

turtlesim is a small turtle simulator that comes with ROS 2, and its node offers several services. Before writing any code, we call them from the command line.

### 1. Start turtlesim

Open a terminal:

```bash
ros2 run turtlesim turtlesim_node
```

A window opens with a turtle in the middle.

??? note "No window?"

    Inside a Docker container, the window has to borrow the screen of the computer outside:

    - Windows: start the X server (installed in the Docker lecture), then start turtlesim again.
    - Ubuntu: run `xhost +local:docker` once **outside** the container, then start turtlesim again.

To move the turtle, open another terminal, run `ros2 run turtlesim turtle_teleop_key`, and use the arrow keys in that terminal. This uses a topic, not a service: it's just for fun.

### 2. List the services

Open another terminal:

```bash
ros2 service list
```

```
/clear
/kill
/reset
/spawn
/turtle1/set_pen
/turtle1/teleport_absolute
/turtle1/teleport_relative
/turtlesim/describe_parameters
/turtlesim/get_parameter_types
/turtlesim/get_parameters
/turtlesim/list_parameters
/turtlesim/set_parameters
/turtlesim/set_parameters_atomically
```

Every node gets the `/turtlesim/...parameters` services automatically. Chapter 5 uses them when it covers parameters.

### 3. Look at a service's type

`/spawn` creates a new turtle. First, check its type:

```bash
ros2 service type /spawn
```

```
turtlesim/srv/Spawn
```

Then look at the fields of that type:

```bash
ros2 interface show turtlesim/srv/Spawn
```

```
float32 x
float32 y
float32 theta
string name # Optional.  A unique name will be created and returned if this is empty
---
string name
```

The request takes a position `x`, `y`, a heading `theta` and a `name`; the response returns the new turtle's name.

### 4. Call a service

```bash
ros2 service call /spawn turtlesim/srv/Spawn "{x: 2.0, y: 2.0, theta: 0.0, name: 'my_turtle'}"
```

```
requester: making request: turtlesim.srv.Spawn_Request(x=2.0, y=2.0, theta=0.0, name='my_turtle')

response:
turtlesim.srv.Spawn_Response(name='my_turtle')
```

A second turtle appears near the bottom-left of the window, and the turtlesim terminal prints (timestamp left out):

```
[INFO] [turtlesim]: Spawning turtle [my_turtle] at x=[2.000000], y=[2.000000], theta=[0.000000]
```

Two things to watch in the request:

- Wrap the whole request in braces `{}`, and put quotes around it.
- Put a space after each colon: `x: 2.0`, not `x:2.0`.

??? note "turtlesim's other services"

    | Service | Type | What it does |
    |---|---|---|
    | `/clear` | `std_srvs/srv/Empty` | Erases the turtles' trails |
    | `/reset` | `std_srvs/srv/Empty` | Back to the start: no trails, no extra turtles, the turtle back in the middle |
    | `/kill` | `turtlesim/srv/Kill` | Removes a turtle by name |
    | `/spawn` | `turtlesim/srv/Spawn` | Creates a new turtle at a given position |
    | `/turtle1/set_pen` | `turtlesim/srv/SetPen` | Sets the pen's colour and width, or lifts it |
    | `/turtle1/teleport_absolute` | `turtlesim/srv/TeleportAbsolute` | Moves the turtle straight to a given position |
    | `/turtle1/teleport_relative` | `turtlesim/srv/TeleportRelative` | Moves forward by a distance and turns by an angle |

    A request with no fields still needs the braces, for example `ros2 service call /clear std_srvs/srv/Empty "{}"`.

### Command summary

| Command | What it does |
|---|---|
| `ros2 service list` | Lists all services (`-t` adds their types) |
| `ros2 service type <service>` | The service's type |
| `ros2 service find <type>` | The other way round: which services have this type |
| `ros2 interface show <type>` | The type's request and response fields |
| `ros2 service call <service> <type> "<request>"` | Calls a service |

For example, with turtlesim running:

```bash
ros2 service find turtlesim/srv/Spawn
```

```
/spawn
```

## Write your own server and client

| File | What you do |
|---|---|
| `src/ch03_service/service_cpp/src/server.cpp` | `TODO 1`: create the service. `TODO 2`: compute the answer in the callback |
| `src/ch03_service/service_cpp/src/client.cpp` | `TODO 1`: create the client and wait for the server. `TODO 2`: send the request and print the answer |
| `src/ch03_service/service_py/service_py/server.py`, `client.py` | The same, in Python |

The type is `example_interfaces/srv/AddTwoInts`, which comes with ROS 2:

```
int64 a
int64 b
---
int64 sum
```

### The code

Open the files and follow the comment above each `TODO`. Each comment tells you the words and the call you need.

??? example "What the files look like at the start"

    === "C++"

        ```cpp title="service_cpp/src/server.cpp"
        --8<-- "tutorial_ws/src/ch03_service/service_cpp/src/server.cpp"
        ```

        ```cpp title="service_cpp/src/client.cpp"
        --8<-- "tutorial_ws/src/ch03_service/service_cpp/src/client.cpp"
        ```

    === "Python"

        ```python title="service_py/service_py/server.py"
        --8<-- "tutorial_ws/src/ch03_service/service_py/service_py/server.py"
        ```

        ```python title="service_py/service_py/client.py"
        --8<-- "tutorial_ws/src/ch03_service/service_py/service_py/client.py"
        ```

### Build and run

```bash
cd ~/tutorial_ws
colcon build --symlink-install --packages-select service_cpp service_py
source install/setup.bash
```

Open two terminals (run `source install/setup.bash` in both):

| Terminal 1 | Terminal 2 |
|---|---|
| `ros2 run service_cpp server` | `ros2 run service_cpp client` |

The client in terminal 2 prints the answer and exits (timestamps left out):

```
[INFO] [add_two_ints_client]: 3 + 7 = 10
```

The server in terminal 1 keeps waiting for the next request; press Ctrl+C to stop it:

```
[INFO] [add_two_ints_server]: ready
[INFO] [add_two_ints_server]: 3 + 7 = 10
```

For the Python version run `ros2 run service_py server` and `ros2 run service_py client`; the output is the same.

## Calling a service inside a callback

The client you wrote above sends a request in `main` and waits right there for the response:

=== "C++"

    ```cpp
    auto future = client->async_send_request(request);
    rclcpp::spin_until_future_complete(node, future);
    ```

=== "Python"

    ```python
    future = client.call_async(request)
    rclpy.spin_until_future_complete(node, future)
    ```

This works fine in `main`, but **you cannot do it inside a callback** (such as a timer callback or a subscriber callback). Whether you call `future.wait()`, `future.get()`, or `rclcpp::spin_until_future_complete` in C++, or `client.call()` or `rclpy.spin_until_future_complete` in Python, waiting for a response inside a callback freezes the program.

The reason is that `spin` is **single-threaded** by default: it runs one callback at a time, and cannot start the next one until the current callback returns. If a callback stops and waits for a service response, while handling that response also waits in line for the same thread, neither can move forward and the whole node **deadlocks**.

![Waiting inside a callback: the single thread is stuck](assets/ch03/callback_blocking.svg)

The right approach is an **asynchronous** call: send the request and return right away, and let ROS 2 run another callback when the response arrives.

![Async: send, return, handle the response later](assets/ch03/callback_async.svg)

=== "C++"

    ```cpp
    client_->async_send_request(request, callback);
    ```

=== "Python"

    ```python
    future = self.client.call_async(request)
    future.add_done_callback(self.on_response)
    ```

Three ready-made demo programs are already in the package, so you don't need to write them; just run them to see the difference:

1. `slow_server`: a slow server that sleeps for 2 seconds before replying, to simulate slow work.
2. `blocking_client` (wrong): calls the service inside a timer callback and waits for the response. It also has a `heartbeat` timer every 0.5 seconds so you can see whether the node is still alive.
3. `async_client` (right): also calls the service every 3 seconds and prints `heartbeat` every 0.5 seconds, but returns right after sending the request and handles the response in a callback.

??? example "slow_server code"

    === "C++"

        ```cpp title="service_cpp/src/slow_server.cpp"
        --8<-- "tutorial_ws/src/ch03_service/service_cpp/src/slow_server.cpp"
        ```

    === "Python"

        ```python title="service_py/service_py/slow_server.py"
        --8<-- "tutorial_ws/src/ch03_service/service_py/service_py/slow_server.py"
        ```

??? example "blocking_client code (wrong)"

    === "C++"

        ```cpp title="service_cpp/src/blocking_client.cpp"
        --8<-- "tutorial_ws/src/ch03_service/service_cpp/src/blocking_client.cpp"
        ```

    === "Python"

        ```python title="service_py/service_py/blocking_client.py"
        --8<-- "tutorial_ws/src/ch03_service/service_py/service_py/blocking_client.py"
        ```

??? example "async_client code (right)"

    === "C++"

        ```cpp title="service_cpp/src/async_client.cpp"
        --8<-- "tutorial_ws/src/ch03_service/service_cpp/src/async_client.cpp"
        ```

    === "Python"

        ```python title="service_py/service_py/async_client.py"
        --8<-- "tutorial_ws/src/ch03_service/service_py/service_py/async_client.py"
        ```

### Run it

Open two terminals (run `source install/setup.bash` in both).

1. **Terminal 1**: start `slow_server` first:

    === "C++"

        ```bash
        ros2 run service_cpp slow_server
        ```

    === "Python"

        ```bash
        ros2 run service_py slow_server
        ```

2. **Terminal 2**: run the broken `blocking_client`. After `calling...`, `heartbeat` stops and the node never moves again:

    === "C++"

        ```bash
        ros2 run service_cpp blocking_client
        ```

    === "Python"

        ```bash
        ros2 run service_py blocking_client
        ```

    Terminal 2 prints (timestamps left out):

    ```
    [INFO] [blocking_client]: heartbeat
    [INFO] [blocking_client]: heartbeat
    [INFO] [blocking_client]: heartbeat
    [INFO] [blocking_client]: heartbeat
    [INFO] [blocking_client]: heartbeat
    [INFO] [blocking_client]: calling...
    ```

    Once it freezes, the Python version stops with Ctrl+C, but **the C++ version ignores Ctrl+C** (it is stuck in `future.wait()`); press **Ctrl+\\** to force it to quit.

3. **Terminal 2**: now run `async_client`. During the 2 seconds while waiting for the response, `heartbeat` keeps printing, and the result arrives 2 seconds later:

    === "C++"

        ```bash
        ros2 run service_cpp async_client
        ```

    === "Python"

        ```bash
        ros2 run service_py async_client
        ```

    Terminal 2 prints (timestamps left out):

    ```
    [INFO] [async_client]: heartbeat
    [INFO] [async_client]: heartbeat
    [INFO] [async_client]: heartbeat
    [INFO] [async_client]: heartbeat
    [INFO] [async_client]: heartbeat
    [INFO] [async_client]: sent 1 + 10
    [INFO] [async_client]: heartbeat
    [INFO] [async_client]: heartbeat
    [INFO] [async_client]: heartbeat
    [INFO] [async_client]: heartbeat
    [INFO] [async_client]: heartbeat
    [INFO] [async_client]: result: 11
    [INFO] [async_client]: heartbeat
    [INFO] [async_client]: sent 2 + 10
    ```

Keep one rule in mind: **do not wait inside a callback** (no waiting on a future, no `spin_until_future_complete`, no `sleep`). Send the request, return, and handle the result in a callback. Another approach is multithreading, covered in the next section.

## Executors and callback groups

### The idea

When you call `spin`, the object behind it that schedules and runs callbacks is called an **executor**.

- **SingleThreadedExecutor**: this is what `spin(node)` uses by default. All callbacks line up and run one at a time; if one blocks, the whole node stops.
- **MultiThreadedExecutor**: uses multiple threads so several callbacks can run at the same time.

Switching to `MultiThreadedExecutor` alone is not enough. You also use **callback groups** to tell the executor which callbacks may run at the same time and which may not:

| Callback group | Callbacks in the same group |
|---|---|
| `MutuallyExclusive` (default) | Run one at a time |
| `Reentrant` | May run at the same time (including multiple copies of the same callback) |

If you do not assign a group, every callback in a node is placed in **the same** `MutuallyExclusive` group. Even with a `MultiThreadedExecutor`, callbacks still run one at a time unless you put them in separate groups.

How to create a callback group and pass it to a timer, client, or subscription:

=== "C++"

    Create one with `create_callback_group(rclcpp::CallbackGroupType::MutuallyExclusive)` (or `Reentrant`), and pass it as the last argument.

    Watch out: store each group as a **member variable**. The node only keeps a `weak_ptr`; if a group is a local variable in the constructor, it is destroyed when the constructor returns, and its timers and clients will never run—with no error message.

=== "Python"

    Create `MutuallyExclusiveCallbackGroup()` or `ReentrantCallbackGroup()`, and pass `callback_group=` when calling `create_timer`, `create_client`, or `create_subscription`.

### Making the blocking client work with callback groups

In the previous section, `blocking_client` deadlocked because the timer callback waiting for the response and the client receiving the response shared the same group and thread. Putting them in separate groups and using a `MultiThreadedExecutor` lets both run at the same time.

![Threads and callback groups: the wait holds only one thread](assets/ch03/callback_groups.svg)

While waiting in the callback, avoid waiting forever. Check `rclcpp::ok()` (`rclpy.ok()` in Python) every 0.1 seconds: when you press Ctrl+C, ROS shuts down, the waiting thread notices and exits the loop, and the program can close cleanly.

A ready-made `groups_client` is already in the package:

??? example "groups_client code"

    === "C++"

        ```cpp title="service_cpp/src/groups_client.cpp"
        --8<-- "tutorial_ws/src/ch03_service/service_cpp/src/groups_client.cpp"
        ```

    === "Python"

        ```python title="service_py/service_py/groups_client.py"
        --8<-- "tutorial_ws/src/ch03_service/service_py/service_py/groups_client.py"
        ```

### Run it

Keep `slow_server` running in Terminal 1, and run `groups_client` in Terminal 2:

=== "C++"

    ```bash
    ros2 run service_cpp groups_client
    ```

=== "Python"

    ```bash
    ros2 run service_py groups_client
    ```

After `calling...`, `heartbeat` keeps printing, and the result arrives 2 seconds later (timestamps left out):

```
[INFO] [groups_client]: heartbeat
[INFO] [groups_client]: heartbeat
[INFO] [groups_client]: heartbeat
[INFO] [groups_client]: heartbeat
[INFO] [groups_client]: heartbeat
[INFO] [groups_client]: calling...
[INFO] [groups_client]: heartbeat
[INFO] [groups_client]: heartbeat
[INFO] [groups_client]: heartbeat
[INFO] [groups_client]: heartbeat
[INFO] [groups_client]: heartbeat
[INFO] [groups_client]: result: 3
[INFO] [groups_client]: heartbeat
[INFO] [groups_client]: calling...
```

### Think about it

- What happens if you put the `ask` timer and the `client` in the same `MutuallyExclusive` group?
- With multiple threads, what can go wrong if two callbacks modify the same variable (such as the robot's state) at the same time? How do you protect it? (`std::mutex` in C++, `threading.Lock` in Python)
- What are the pros and cons of the async approach in the previous section versus the multithreaded approach here?

## Try it

1. Start the client first and the server a few seconds later. The client waits, and gets its answer as soon as the server appears:
   ```
   [INFO] [add_two_ints_client]: waiting for service...
   [INFO] [add_two_ints_client]: waiting for service...
   [INFO] [add_two_ints_client]: 3 + 7 = 10
   ```
2. While the server runs, ask it from the command line, no client needed:
   ```bash
   ros2 service call /add_two_ints example_interfaces/srv/AddTwoInts "{a: 1, b: 2}"
   ```
   ```
   requester: making request: example_interfaces.srv.AddTwoInts_Request(a=1, b=2)

   response:
   example_interfaces.srv.AddTwoInts_Response(sum=3)
   ```
3. Pair the Python server with the C++ client. Does the client get its answer?
   Yes: as with topics, a service only cares about the name and the type, not which language the node is written in.

## Solution

Try it yourself first, and look only when you're stuck.

??? success "Solution"

    === "C++"

        ```cpp title="service_cpp/src/server.cpp"
        --8<-- "tutorial_ws_solution/src/ch03_service/service_cpp/src/server.cpp"
        ```

        ```cpp title="service_cpp/src/client.cpp"
        --8<-- "tutorial_ws_solution/src/ch03_service/service_cpp/src/client.cpp"
        ```

    === "Python"

        ```python title="service_py/service_py/server.py"
        --8<-- "tutorial_ws_solution/src/ch03_service/service_py/service_py/server.py"
        ```

        ```python title="service_py/service_py/client.py"
        --8<-- "tutorial_ws_solution/src/ch03_service/service_py/service_py/client.py"
        ```
