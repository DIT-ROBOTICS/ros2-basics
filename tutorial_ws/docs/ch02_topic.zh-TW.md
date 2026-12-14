# 第 2 章：Topic

目標：先認識 topic 和 message，再自己寫一對 node：talker 每 0.5 秒在 topic `test_topic` 上送出 `hello N`，listener 收到後印出來。

## 什麼是 topic

**topic** 是 node 之間最常用的通訊方式，像一個有名字的廣播頻道：

- **publisher**（發布者）把資料送到 topic 上，這個動作叫 **publish**。
- **subscriber**（訂閱者）**subscribe** 這個 topic，topic 上有新資料就會收到。
- 在 topic 上傳的每一筆資料叫 **message**。

![Topic：publisher 把 message 送到 topic，每個 subscriber 都會收到](assets/ch02/topic.gif)

<small>圖片來源：ROS 2 官方文件 [Understanding topics](https://docs.ros.org/en/humble/Tutorials/Beginner-CLI-Tools/Understanding-ROS2-Topics/Understanding-ROS2-Topics.html)</small>

- 一個 topic 可以有很多個 subscriber，每一個都會收到同一份 message。
- 也可以有很多個 publisher，但通常一個 topic 只有一個 publisher，資料從哪裡來比較清楚。
- publisher 不知道誰在聽，也不等人回答，只管一直送。適合連續的資料，例如感測器讀數、機器人的位置。

## 常見 message

每個 topic 有固定的 **message 型別**，規定一筆 message 裡有哪些欄位。publisher 和 subscriber 必須用同一個型別。

型別的名字寫成 `package/msg/名稱`，用 `ros2 interface show` 可以看它有哪些欄位：

```bash
ros2 interface show geometry_msgs/msg/Point
```

```
# This contains the position of a point in free space
float64 x
float64 y
float64 z
```

每一行是「欄位型別 欄位名稱」，`#` 開頭的是註解。常用的有：

| 型別 | 欄位 | 用來 |
|---|---|---|
| `std_msgs/msg/String` | `string data` | 一段文字。這一章用的就是它 |
| `std_msgs/msg/Int32`、`Float64`…… | `data` | 一個數字 |
| `geometry_msgs/msg/Point` | `x`、`y`、`z` | 一個位置 |
| `geometry_msgs/msg/Twist` | `linear`、`angular`（各有 `x`、`y`、`z`） | 速度和角速度，例如叫底盤怎麼動 |
| `geometry_msgs/msg/Quaternion` | `x`、`y`、`z`、`w` | 一個方向（四元數），第 6 章 TF 會用到 |

??? example "Twist 的欄位，以及怎麼在程式裡填"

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

    欄位裡還可以有別的 message：`linear` 本身是一個 `Vector3`，裡面才是 `x`、`y`、`z`。

    讓機器人以速度 1 往前走，同時以角速度 1 逆時針轉：

    === "C++"

        ```cpp
        geometry_msgs::msg::Twist vel;  // 沒填的欄位都是 0
        vel.linear.x = 1.0;
        vel.angular.z = 1.0;
        ```

    === "Python"

        ```python
        vel = Twist()  # 沒填的欄位都是 0
        vel.linear.x = 1.0
        vel.angular.z = 1.0
        ```

        Python 要寫 `1.0`，不能寫 `1`：`float64` 欄位放整數會出錯 `AssertionError: The 'x' field must be of type 'float'`。

    ROS 2 的座標規定（[REP 103](https://www.ros.org/reps/rep-0103.html)）：x 朝前、y 朝左、z 朝上；旋轉以逆時針為正。

## 寫自己的 talker 和 listener

| 檔案 | 你要做的 |
|---|---|
| `src/ch02_topic/topic_cpp/src/talker.cpp` | `TODO 1`：建立 publisher。`TODO 2`：建立 message 並 publish |
| `src/ch02_topic/topic_cpp/src/listener.cpp` | `TODO 1`：建立 subscription。`TODO 2`：在 callback 裡印出收到的內容 |
| `src/ch02_topic/topic_py/topic_py/talker.py`、`listener.py` | 同上，Python 版 |

node、timer、spin 已經寫好了，寫法和第 1 章一樣。

### 程式

打開檔案，照著 `TODO` 上面的註解寫。每個 `TODO` 的註解會告訴你要用到的名詞和寫法。

??? example "檔案一開始的樣子"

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

### 編譯、執行

```bash
cd ~/tutorial_ws
colcon build --symlink-install --packages-select topic_cpp topic_py
source install/setup.bash
```

開兩個 terminal（都要 `source install/setup.bash`）：

| Terminal 1 | Terminal 2 |
|---|---|
| `ros2 run topic_cpp talker` | `ros2 run topic_cpp listener` |

Terminal 2 應該看到（省略時間戳記）：

```
[INFO] [listener]: I heard: hello 1
[INFO] [listener]: I heard: hello 2
[INFO] [listener]: I heard: hello 3
```

如果 talker 先跑了一陣子才開 listener，第一行就不是 `hello 1`：listener 只收得到它開始訂閱之後才送出的 message。

## 用指令看 topic

不用寫程式，也可以在 terminal 裡看 topic、送 message。除錯時很常用。

| 指令 | 做什麼 |
|---|---|
| `ros2 topic list` | 列出所有 topic（加 `-t` 會一起列出型別） |
| `ros2 topic echo <topic>` | 印出 topic 上的 message |
| `ros2 topic info <topic>` | 型別、有幾個 publisher 和 subscriber |
| `ros2 topic hz <topic>` | message 每秒來幾筆 |
| `ros2 topic pub <topic> <型別> "<內容>"` | 從 terminal 送 message |

先在一個 terminal 執行 talker（`ros2 run topic_cpp talker`），再開另一個 terminal 試試看（記得 `source install/setup.bash`）。以下都是 talker 執行時的真實輸出。

```bash
ros2 topic list -t
```

```
/parameter_events [rcl_interfaces/msg/ParameterEvent]
/rosout [rcl_interfaces/msg/Log]
/test_topic [std_msgs/msg/String]
```

`/parameter_events` 和 `/rosout` 是 ROS 2 自己用的 topic，每次都會看到。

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

每筆 message 用 `---` 隔開，按 Ctrl+C 停止。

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

talker 每 0.5 秒送一次，所以是每秒 2 筆。

最後換成 listener：停掉 talker，執行 listener（`ros2 run topic_cpp listener`），再從另一個 terminal 送一筆 message 給它：

```bash
ros2 topic pub --once /test_topic std_msgs/msg/String "{data: 'hi from terminal'}"
```

listener 會印出：

```
[INFO] [listener]: I heard: hi from terminal
```

- `"{data: 'hi from terminal'}"` 是 message 的內容：`欄位: 值`，外面加大括號和引號。
- `--once` 只送一次。不加的話會每秒送一次，直到按 Ctrl+C；`--rate 5` 可以改成每秒 5 次。

## QoS

**QoS**（Quality of Service，服務品質）是一組設定，決定 publisher 和 subscriber 之間「怎麼送」message。每個 publisher 和 subscriber 都有自己的 QoS。

最常用的兩個設定是 **Reliability**（可靠性）和 **Durability**（持久性）：

| 設定 | 選項 | 意思 |
|---|---|---|
| Reliability | `RELIABLE` | 訊息掉了會重送，保證送到（預設） |
| | `BEST_EFFORT` | 訊息掉了就算了，不重送，適合高頻的感測器資料 |
| Durability | `VOLATILE` | subscriber 只收得到「訂閱之後」才發的訊息（預設） |
| | `TRANSIENT_LOCAL` | publisher 會保留最後幾筆訊息，晚加入的 subscriber 也收得到 |

前面寫 `create_publisher(..., 10)` 和 `create_subscription(..., 10)` 時，裡面的 `10` 就是一組預設 QoS：`RELIABLE` 加上 `VOLATILE`，佇列長度 10（C++ 寫成 `rclcpp::QoS(10)`）。

如果 publisher 和 subscriber 的 QoS 不相容，**subscriber 會完全收不到訊息**。程式不會報錯，只會在 log 裡印一行 warning：

- subscriber 要 `RELIABLE`，但 publisher 只給 `BEST_EFFORT` → 收不到。
- subscriber 要 `TRANSIENT_LOCAL`，但 publisher 只給 `VOLATILE` → 收不到。

### Latched topic：只發一次的資料

地圖、設定這類資料通常只發一次。如果用預設的 `VOLATILE`，比 publisher 晚啟動的 subscriber 就永遠收不到。

這種「發一次、晚加入的人也能拿到最後一筆」的 topic 常叫 **latched topic**。做法是把兩邊的 Durability 都設成 `TRANSIENT_LOCAL`：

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

package 裡已經附好一個現成的示範程式 `qos_demo`，不用自己寫，直接執行就能看到差別。它有三種模式：`pub` 只發一次地圖名稱、`sub_default` 用預設 QoS 訂閱、`sub_latched` 用 latched QoS 訂閱。

??? example "qos_demo 程式"

    === "C++"

        ```cpp title="topic_cpp/src/qos_demo.cpp"
        --8<-- "tutorial_ws/src/ch02_topic/topic_cpp/src/qos_demo.cpp"
        ```

    === "Python"

        ```python title="topic_py/topic_py/qos_demo.py"
        --8<-- "tutorial_ws/src/ch02_topic/topic_py/topic_py/qos_demo.py"
        ```

開兩個 terminal（都要 `source install/setup.bash`）。

1. **Terminal 1** 先啟動 publisher（只發一次，之後保持開著）：

    === "C++"

        ```bash
        ros2 run topic_cpp qos_demo pub
        ```

    === "Python"

        ```bash
        ros2 run topic_py qos_demo pub
        ```

2. **Terminal 2** 用預設 QoS 訂閱：什麼都收不到（按 Ctrl+C 停掉）：

    === "C++"

        ```bash
        ros2 run topic_cpp qos_demo sub_default
        ```

    === "Python"

        ```bash
        ros2 run topic_py qos_demo sub_default
        ```

3. **Terminal 2** 改用 latched QoS 訂閱：馬上就會收到之前發的那一筆：

    === "C++"

        ```bash
        ros2 run topic_cpp qos_demo sub_latched
        ```

    === "Python"

        ```bash
        ros2 run topic_py qos_demo sub_latched
        ```

    Terminal 2 會印出（省略時間戳記）：

    ```
    [INFO] [map_listener]: got map: warehouse
    ```

### 查看 topic 的 QoS

`ros2 topic info` 加上 `-v`（verbose，詳細模式）會列出每個 publisher 和 subscriber 的 QoS：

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

用 `ros2 topic echo` 看 latched topic 時，也要加上對應的 QoS 參數，才收得到之前發過的訊息：

```bash
ros2 topic echo --once --qos-durability transient_local --qos-reliability reliable /map_name
```

```
data: warehouse
---
```

以後遇到「topic 名稱沒拼錯、卻完全收不到訊息」時，第一件事就是用 `ros2 topic info -v` 比對兩邊的 QoS。

## 試試看

1. C++ 的 talker 配 Python 的 listener（`ros2 run topic_py listener`），收得到嗎？
   收得到：topic 只看名字和 message 型別，不管 node 是用什麼語言寫的。
2. 把 listener 的 topic 名稱改成 `test_topik`，重新 build 再執行。會看到錯誤訊息嗎？
   不會。程式正常執行，只是什麼都收不到。這時就用 `ros2 topic list` 檢查兩邊的名稱是不是一樣。

## 解答

先自己寫，卡住再看。

??? success "解答"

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
