# Chapter 1: ROS 2 basics: node and package

This chapter has three parts: first what ROS 2 does, then your first node, then a package of your own to put the node in.

## What ROS 2 does

### A robot does many things at once

Think of a robot that drives on its own. At the same time it:

- reads its sensors: the LiDAR scans its surroundings, the IMU measures how far it has turned, the wheel encoders measure how far it has gone
- works out where it is
- plans how to reach its goal
- drives the motors

Put all of that in one program and the program gets big and messy: a change in one place can break another, and it's hard to split the work between several people.

### One job, one node

ROS 2 writes each job as a small, separate program called a **node**. Nodes run on their own, and get the data they need from other nodes.

```mermaid
graph LR
  lidar([LiDAR node]) -- scan data --> loc([localization node])
  loc -- robot position --> nav([navigation node])
  main([main node]) -- goal --> nav
  nav -- velocity command --> chassis([chassis node])
```

Each rounded box is a node, and each arrow is data passed between nodes. Splitting the work like this means:

- One person can own one node without getting in anyone's way.
- To swap the LiDAR, you replace the LiDAR node; the other nodes stay the same.
- A node written in C++ and a node written in Python can pass data to each other directly.
- Many nodes are already written by others (navigation, visualization, ...): install them and use them.

### How nodes pass data

ROS 2 has three main ways, and the next chapters cover them one by one:

| Way | Like | Example on a robot | Chapter |
|---|---|---|---|
| topic | a broadcast: keeps sending, anyone can listen | the LiDAR sends scans several times a second | 2 |
| service | a question and an answer | at the start of a match, ask which strategy to use | 3 |
| action | a task handed over: takes a while, reports progress | tell navigation to drive to a point; it reports how far is left | 4 |

This chapter doesn't pass any data yet: you write one node that runs on its own.

!!! note "ROS 1 and ROS 2"

    Online, or in older club notes, you may find ROS 1 (for example `rosrun`, `catkin_make`). ROS 1 and ROS 2 are two different systems with different commands and code, so don't mix them. This tutorial uses ROS 2 Humble throughout.

## Open the environment

ROS 2 is installed in a Docker container (covered in the Docker lecture). This tutorial's `docker/` folder holds the Dockerfile and docker-compose file from the Docker lecture; just follow these steps.

Type the commands below in your computer's terminal: PowerShell on Windows, Terminal on macOS or Linux.

The first time: download the tutorial's files, then create and start the container (this downloads the ROS 2 image, so it takes a while):

```bash
git clone https://github.com/DIT-ROBOTICS/ros2-basics.git
cd ros2-basics/docker
docker compose up -d --build
```

Each time you need a terminal, run this in the `ros2-basics/docker` folder:

```bash
docker compose exec ros2 bash
```

You're now in `~/tutorial_ws` inside the container, with ROS 2 already set up. This folder is `ros2-basics/tutorial_ws` on your computer: open it in VS Code to edit files, and the container sees the changes right away.

When you're done, stop the container, and start it again next time:

```bash
docker compose stop    # stop it
docker compose start   # start it again next time, no new download
```

## Terminal basics

The **terminal** is a window where you type commands. Almost every step of this tutorial happens in one.

The program in the terminal that reads and runs your commands is the **shell**. PowerShell on Windows is one shell; inside the container you entered with `docker compose exec ros2 bash`, the shell is Linux's **bash**. Type the commands in this section, and in the rest of the tutorial, in the container's bash. Type a command and press Enter, and bash runs it.

Spaces split a command line into parts:

```bash
ls -la ~/tutorial_ws
```

- `ls`: the **command**, what to do (list a folder's contents).
- `-la`: **options**, starting with `-`, change how the command works (`-l` details, `-a` include hidden files).
- `~/tutorial_ws`: the **argument**, what the command works on.

Options and arguments together are the command's **args**. Put a space between the command and each arg, and mind upper and lower case.

### Common Linux commands

| Command | What it does |
|---|---|
| `pwd` | Prints the folder you're in (**p**rint **w**orking **d**irectory) |
| `ls`, `ls -la` | Lists a folder's contents. `-l` shows details, `-a` includes hidden files |
| `cd path`, `cd ..`, `cd ~` | Changes folder. `..` is one level up, `~` is your home folder |
| `mkdir name`, `mkdir -p a/b/c` | Creates a folder. `-p` creates several levels at once |
| `cp fileA fileB`, `cp -r folderA folderB` | Copies. Copying a folder needs `-r` |
| `mv old new` | Moves or renames |
| `rm file`, `rm -r folder` | Deletes. Deleting a folder needs `-r`; there is no undo |
| `cat file` | Prints a file, good for short files |
| `less file` | Shows a file page by page, good for long files; press `q` to quit |
| `clear` | Clears the terminal screen |

### Keys and processes

| Key or command | What it does |
|---|---|
| `Tab` | Completes a command or path, for example type `source /o` and press `Tab`. When there are several options, press `Tab` twice to list them |
| Ctrl+C | Stops the running program |
| Ctrl+Z | **Pauses** the program, it doesn't stop it: it stays in the background. See it with `jobs`, stop it with `kill %1` |
| `ps`, `kill <PID>` | Lists running programs with their number (PID); then stop one by its number |

## Part 1: Your first node

Goal: write a node that prints `hello N` once a second.

### How this node works

The `main` of every node program takes the same four steps:

1. **Initialize ROS 2**: every node program does this first.
2. **Create the node**: give it a name, here `hello`.
3. **Spin**: the node starts waiting for things to happen, until you press Ctrl+C.
4. **Shut down**: close ROS 2.

Step 3 is the key one. A node spends most of its time waiting: for time to pass, for data to arrive. When something happens, spin calls a function you chose in advance. A function that is called when something happens is a **callback**.

This node waits for one second to pass, so it uses a **timer**:

- A timer fires at a fixed interval, like an alarm clock.
- Each time it fires, spin calls your callback once.
- Your callback adds 1 to a counter and prints `hello N` with the **logger**. The logger is ROS 2's `printf`: every line it prints carries the node's name.

### How the code is organized

Almost every ROS 2 node program looks like this: a class that **inherits** from ROS 2's `Node`.

- **Inherit from `Node`**: your class is a node, and gets everything `Node` already provides, such as `create_timer` and `get_logger`, and in later chapters `create_publisher` and `create_service`.
- **Constructor**: runs once, when the node is created. It gives the node its name and creates what the node uses (timers, publishers, ...).
- **Member functions**: the callbacks go here.
- **Member variables**: things that must stay around, such as the timer and the `count`.
- **`main`**: the four steps above; step 2 creates an object of this class.

=== "C++"

    ```cpp
    class Hello : public rclcpp::Node      // inherit from Node
    {
    public:
      Hello() : Node("hello")              // constructor: the node's name
      {
        // create timers, publishers, ...
      }

    private:
      void on_timer() { /* callback */ }   // member function
      rclcpp::TimerBase::SharedPtr timer_; // member variables
      int count_ = 0;
    };

    int main(int argc, char ** argv)
    {
      rclcpp::init(argc, argv);              // 1. initialize
      auto node = std::make_shared<Hello>(); // 2. create the node
      rclcpp::spin(node);                    // 3. spin
      rclcpp::shutdown();                    // 4. clean up
    }
    ```

=== "Python"

    ```python
    class Hello(Node):                     # inherit from Node
        def __init__(self):                # constructor
            super().__init__('hello')      # the node's name
            self.count = 0                 # member variable
            # create timers, publishers, ...

        def on_timer(self):                # member function: a callback
            ...

    def main():
        rclpy.init()                       # 1. initialize
        node = Hello()                     # 2. create the node
        rclpy.spin(node)                   # 3. spin
        rclpy.shutdown()                   # 4. clean up
    ```

Every node in the later chapters has this shape; only what the constructor creates changes.

### What you do

| File | What you do |
|---|---|
| `src/ch01_basics/hello_cpp/src/hello.cpp` | `TODO 1`: create a timer. `TODO 2`: count and print in the callback |
| `src/ch01_basics/hello_py/hello_py/hello.py` | The same, in Python |

`CMakeLists.txt`, `package.xml` and `setup.py` are already written. Leave them alone for now: part 2 explains them.

### The code

Open the file and follow the comment above each `TODO`. Each comment tells you the words and the call you need.

??? example "What the file looks like at the start"

    === "C++"

        ```cpp title="hello_cpp/src/hello.cpp"
        --8<-- "tutorial_ws/src/ch01_basics/hello_cpp/src/hello.cpp"
        ```

    === "Python"

        ```python title="hello_py/hello_py/hello.py"
        --8<-- "tutorial_ws/src/ch01_basics/hello_py/hello_py/hello.py"
        ```

### Build and run

```bash
cd ~/tutorial_ws
colcon build --symlink-install --packages-select hello_cpp hello_py
source install/setup.bash
ros2 run hello_cpp hello
```

Once the `TODO`s are done, you should see this (press Ctrl+C to stop; each line also has a timestamp, left out here):

```
[INFO] [hello]: node started
[INFO] [hello]: hello 1
[INFO] [hello]: hello 2
[INFO] [hello]: hello 3
```

`[hello]` is the node's name. For the Python version run `ros2 run hello_py hello`; the output is the same.

### Try it

1. While the node runs, open another terminal (run `source install/setup.bash` first) and type `ros2 node list`. You'll see `/hello`.
2. Comment out the `rclcpp::spin(node);` line in `main`, rebuild and run again. What happens, and why?

??? note "Answer to question 2"

    It prints `node started` and exits right away, without a single `hello 1`. The timer exists, but without spin nothing waits for the time to pass, so the callback is never called and `main` runs straight to the end.

### Solution

Try it yourself first, and look only when you're stuck.

??? success "Solution"

    === "C++"

        ```cpp title="hello_cpp/src/hello.cpp"
        --8<-- "tutorial_ws_solution/src/ch01_basics/hello_cpp/src/hello.cpp"
        ```

    === "Python"

        ```python title="hello_py/hello_py/hello.py"
        --8<-- "tutorial_ws_solution/src/ch01_basics/hello_py/hello_py/hello.py"
        ```

## Part 2: Build your own package

We made part 1's package for you. In this part you build one from scratch and move your `hello` into it.
Once you've done it yourself, you can read the `CMakeLists.txt`, `package.xml` and `setup.py` in every later chapter.

### The words first

- **package**: the smallest unit of ROS 2 code you can share. It is a folder that holds:
    - the code
    - `package.xml`: the package's name and which other packages it depends on
    - `CMakeLists.txt` (C++) or `setup.py` (Python): how to build it and where to install it
- **workspace**: a folder with many packages. All the source code goes under `src/`.
- **colcon build**: builds the packages in the workspace and creates three folders: `build/` (intermediate files), `install/` (the built programs) and `log/`.
- **source install/setup.bash**: tells this terminal which packages are in `install/`. Without it, `ros2 run` can't find your package.

### C++

#### 1. Create the package

```bash
cd ~/tutorial_ws/src/ch01_basics
ros2 pkg create --build-type ament_cmake my_hello_cpp --dependencies rclcpp
```

- `--build-type ament_cmake`: a C++ package
- `--dependencies rclcpp`: this package uses `rclcpp`, so it gets written into `package.xml` and `CMakeLists.txt` for you

#### 2. Add the code

Copy the `hello.cpp` you wrote in part 1:

```bash
cp hello_cpp/src/hello.cpp my_hello_cpp/src/
```

#### 3. Add three lines to CMakeLists.txt

Open `my_hello_cpp/CMakeLists.txt` and add these lines **before** the final `ament_package()`:

```cmake
--8<-- "tutorial_ws_solution/src/ch01_basics/my_hello_cpp/CMakeLists.txt:24:26"
```

| Line | Meaning |
|---|---|
| `add_executable(hello src/hello.cpp)` | Build `src/hello.cpp` into an executable called `hello` |
| `ament_target_dependencies(hello rclcpp)` | `hello` uses `rclcpp`: find its headers and libraries when building |
| `install(TARGETS hello DESTINATION lib/${PROJECT_NAME})` | Install `hello` into `install/`, so `ros2 run` can find it |

Leave the rest of the generated file as it is:

- `add_compile_options(-Wall -Wextra -Wpedantic)`: makes the compiler report more warnings
- `find_package(rclcpp REQUIRED)`: finds the `rclcpp` package
- `if(BUILD_TESTING) ... endif()`: automatic code-style checks, not used in this tutorial

#### 4. Build and run

```bash
cd ~/tutorial_ws
colcon build --symlink-install --packages-select my_hello_cpp
source install/setup.bash
ros2 run my_hello_cpp hello
```

The output should be the same as in part 1.

### Python

#### 1. Create the package

```bash
cd ~/tutorial_ws/src/ch01_basics
ros2 pkg create --build-type ament_python my_hello_py --dependencies rclpy
```

#### 2. Add the code

Python code goes in the subfolder with the same name as the package:

```bash
cp hello_py/hello_py/hello.py my_hello_py/my_hello_py/
```

#### 3. Add one line to setup.py

Open `my_hello_py/setup.py` and add a line under `console_scripts`:

```python
--8<-- "tutorial_ws_solution/src/ch01_basics/my_hello_py/setup.py:25:29"
```

It means: create an executable called `hello` that calls `main()` in `my_hello_py/hello.py`.

#### 4. Build and run

```bash
cd ~/tutorial_ws
colcon build --symlink-install --packages-select my_hello_py
source install/setup.bash
ros2 run my_hello_py hello
```

### Compare

Open `src/ch01_basics/hello_cpp/CMakeLists.txt` and `src/ch02_topic/topic_cpp/CMakeLists.txt`. You'll find the same three lines, one set per node.
Every later chapter works this way: we create the package, and you focus on the node. To add a node of your own, add those three lines (or the one `setup.py` line) as in this part.

### Common errors

We saw each of these messages by getting one step wrong:

| You see | Cause | Fix |
|---|---|---|
| `Package 'my_hello_cpp' not found` | This terminal hasn't run `source install/setup.bash` (every new terminal needs it) | `source install/setup.bash` |
| `No executable found` | `add_executable` or `install` is missing (Python: the `console_scripts` line), or you didn't rebuild after the change | Add it and run `colcon build` again |
| `fatal error: rclcpp/rclcpp.hpp: No such file or directory` | `ament_target_dependencies(hello rclcpp)` is missing | Add it and run `colcon build` again |

### Solution

`my_hello_cpp` and `my_hello_py` in `tutorial_ws/src/ch01_basics/` on the repo's `solution` branch are the two packages as `ros2 pkg create` makes them, plus this part's changes. Try it yourself first, and compare only when you're stuck.

## This chapter's ROS 2 commands

The ROS 2 commands from this chapter, to look up later.

| Command | What it does |
|---|---|
| `colcon build` | Builds; run it in the workspace (`~/tutorial_ws`) |
| `source install/setup.bash` | Lets this terminal find the packages you just built; do it in every new terminal |
| `ros2 run <package> <executable>` | Runs a node |
| `ros2 pkg create <name> --build-type ament_cmake` | Creates a package; run it in `src/` |
| `ros2 node list` | Lists the running nodes |
| `ros2 --help` | Shows what `ros2` commands exist |
