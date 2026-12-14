# 第 3 章：Service

目標：先用 turtlesim 認識 service，再自己寫一個 server（伺服端）和一個 client（客戶端）：client 問「3 + 7 是多少？」，server 回答 `10`。

## 什麼是 service

**service** 是一問一答的通訊：

- **client** 送出一個 **request**（請求）。
- **server** 收到後處理，回傳一個 **response**（回應）。

![Service：client 送出 request，server 回傳 response](assets/ch03/service.gif)

<small>圖片來源：ROS 2 官方文件 [Understanding services](https://docs.ros.org/en/humble/Tutorials/Beginner-CLI-Tools/Understanding-ROS2-Services/Understanding-ROS2-Services.html)</small>

上一章的 topic 是 publisher 一直送、誰想聽誰聽；service 則是有人問才回答，而且答案只回給問的人。

| | topic | service |
|---|---|---|
| 兩邊叫什麼 | publisher、subscriber | client、server |
| 資料怎麼走 | 單向，一直送 | 一問一答 |
| 同一個名稱上 | 可以有很多 publisher、很多 subscriber | 可以有很多 client，server 通常只有一個 |
| 型別 | message（`.msg`） | service 型別（`.srv`） |
| 適合 | 連續的資料：感測器、位置 | 偶爾做一次的事：生一隻烏龜、開始一個任務 |

**service 型別**規定 request 和 response 各有哪些欄位。中間的 `---` 把兩邊隔開：上面是 request，下面是 response。

## 用 turtlesim 玩 service

turtlesim 是 ROS 2 附的小烏龜模擬器，它的 node 提供了好幾個 service。我們先不寫程式，用指令來呼叫它們。

### 1. 開啟 turtlesim

開一個 terminal：

```bash
ros2 run turtlesim turtlesim_node
```

會跳出一個視窗，中間有一隻烏龜。

??? note "沒有跳出視窗？"

    在 Docker container 裡，視窗要「借」外面電腦的螢幕來顯示：

    - Windows：先開著 Xserver（Docker 課裝過），再重新執行 turtlesim。
    - Ubuntu：在 container **外面**執行一次 `xhost +local:docker`，再重新執行 turtlesim。

想讓烏龜動起來，可以再開一個 terminal 執行 `ros2 run turtlesim turtle_teleop_key`，在那個 terminal 裡用方向鍵控制。這一步是用 topic，和 service 無關，玩玩就好。

### 2. 列出 service

再開一個 terminal：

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

`/turtlesim/...parameters` 那幾個是每個 node 都會自動有的，第 5 章講 parameter 時再用。

### 3. 看 service 的型別

`/spawn` 會生出一隻新烏龜。先看它用什麼型別：

```bash
ros2 service type /spawn
```

```
turtlesim/srv/Spawn
```

再看這個型別有哪些欄位：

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

request 要給位置 `x`、`y`、朝向 `theta` 和名字 `name`；response 回傳新烏龜的名字。

### 4. 呼叫 service

```bash
ros2 service call /spawn turtlesim/srv/Spawn "{x: 2.0, y: 2.0, theta: 0.0, name: 'my_turtle'}"
```

```
requester: making request: turtlesim.srv.Spawn_Request(x=2.0, y=2.0, theta=0.0, name='my_turtle')

response:
turtlesim.srv.Spawn_Response(name='my_turtle')
```

視窗左下角多了一隻烏龜，turtlesim 的 terminal 也印出（省略時間戳記）：

```
[INFO] [turtlesim]: Spawning turtle [my_turtle] at x=[2.000000], y=[2.000000], theta=[0.000000]
```

request 的寫法要注意兩件事：

- 整個 request 用大括號 `{}` 包起來，外面再加引號。
- 冒號後面一定要有一個空格：`x: 2.0`，不是 `x:2.0`。

??? note "turtlesim 的其他 service"

    | service | 型別 | 做什麼 |
    |---|---|---|
    | `/clear` | `std_srvs/srv/Empty` | 清掉烏龜走過的痕跡 |
    | `/reset` | `std_srvs/srv/Empty` | 回到一開始：清痕跡、刪掉多的烏龜、烏龜回到中間 |
    | `/kill` | `turtlesim/srv/Kill` | 用名字刪掉一隻烏龜 |
    | `/spawn` | `turtlesim/srv/Spawn` | 在指定位置生一隻新烏龜 |
    | `/turtle1/set_pen` | `turtlesim/srv/SetPen` | 設定畫筆的顏色、粗細，或停筆 |
    | `/turtle1/teleport_absolute` | `turtlesim/srv/TeleportAbsolute` | 把烏龜直接移到指定位置 |
    | `/turtle1/teleport_relative` | `turtlesim/srv/TeleportRelative` | 從現在的位置往前走一段、轉一個角度 |

    沒有欄位的 request 也要寫大括號，例如 `ros2 service call /clear std_srvs/srv/Empty "{}"`。

### 指令整理

| 指令 | 做什麼 |
|---|---|
| `ros2 service list` | 列出所有 service（加 `-t` 會一起列出型別） |
| `ros2 service type <service>` | 這個 service 的型別 |
| `ros2 service find <型別>` | 反過來：哪些 service 是這個型別 |
| `ros2 interface show <型別>` | 型別的 request、response 欄位 |
| `ros2 service call <service> <型別> "<request>"` | 呼叫 service |

例如 turtlesim 開著時：

```bash
ros2 service find turtlesim/srv/Spawn
```

```
/spawn
```

## 寫自己的 server 和 client

| 檔案 | 你要做的 |
|---|---|
| `src/ch03_service/service_cpp/src/server.cpp` | `TODO 1`：建立 service。`TODO 2`：在 callback 裡算出答案 |
| `src/ch03_service/service_cpp/src/client.cpp` | `TODO 1`：建立 client，等 server 出現。`TODO 2`：送出 request，印出答案 |
| `src/ch03_service/service_py/service_py/server.py`、`client.py` | 同上，Python 版 |

這裡用的型別是 ROS 2 附的 `example_interfaces/srv/AddTwoInts`：

```
int64 a
int64 b
---
int64 sum
```

### 程式

打開檔案，照著 `TODO` 上面的註解寫。每個 `TODO` 的註解會告訴你要用到的名詞和寫法。

??? example "檔案一開始的樣子"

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

### 編譯、執行

```bash
cd ~/tutorial_ws
colcon build --symlink-install --packages-select service_cpp service_py
source install/setup.bash
```

開兩個 terminal（都要 `source install/setup.bash`）：

| Terminal 1 | Terminal 2 |
|---|---|
| `ros2 run service_cpp server` | `ros2 run service_cpp client` |

Terminal 2 的 client 印出答案就結束了（省略時間戳記）：

```
[INFO] [add_two_ints_client]: 3 + 7 = 10
```

Terminal 1 的 server 會繼續等下一個 request，按 Ctrl+C 停止：

```
[INFO] [add_two_ints_server]: ready
[INFO] [add_two_ints_server]: 3 + 7 = 10
```

Python 版用 `ros2 run service_py server` 和 `ros2 run service_py client`，輸出一樣。

## 在 callback 裡呼叫 service

前面寫的 client 在 `main` 裡送出 request 後，直接等回覆：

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

這樣寫在 `main` 裡沒問題，但**不能搬進 callback 裡**（例如 timer 或 subscriber 的 callback）。不管在 C++ 裡呼叫 `future.wait()`、`future.get()`、`rclcpp::spin_until_future_complete`，或在 Python 裡呼叫 `client.call()`、`rclpy.spin_until_future_complete`，只要放在 callback 裡等回覆，程式就會卡住。

原因是 `spin` 預設是**單執行緒**（single-threaded）：同一時間只跑一個 callback，必須等目前的 callback 結束，才能輪到下一個。如果 callback 停在原地等 service 回覆，而「處理這筆回覆」本身也要排隊等同一個執行緒，結果就是誰也動不了，整個 node **卡死**（deadlock）。

![在 callback 裡等回覆：單執行緒卡住](assets/ch03/callback_blocking.svg)

正確的做法是**非同步**（asynchronous）呼叫：送出 request 後馬上 return，等回覆到了，再由 ROS 2 自動呼叫另一個 callback 來處理結果。

![非同步：送出就 return，回覆到了再處理](assets/ch03/callback_async.svg)

=== "C++"

    ```cpp
    client_->async_send_request(request, callback);
    ```

=== "Python"

    ```python
    future = self.client.call_async(request)
    future.add_done_callback(self.on_response)
    ```

package 裡已經附好三個現成的示範程式，不用自己寫，直接執行就能看到差別：

1. `slow_server`：一個很慢的 server，收到 request 後先停 2 秒再回答，模擬耗時的工作。
2. `blocking_client`（錯誤示範）：在 timer callback 裡呼叫 service 並等待回覆，另外有一個每 0.5 秒印一次 `heartbeat` 的 timer，用來觀察 node 有沒有卡住。
3. `async_client`（正確寫法）：同樣每 3 秒呼叫一次 service、每 0.5 秒印一次 `heartbeat`，但送出 request 後立刻 return，回覆由 callback 接。

??? example "slow_server 程式"

    === "C++"

        ```cpp title="service_cpp/src/slow_server.cpp"
        --8<-- "tutorial_ws/src/ch03_service/service_cpp/src/slow_server.cpp"
        ```

    === "Python"

        ```python title="service_py/service_py/slow_server.py"
        --8<-- "tutorial_ws/src/ch03_service/service_py/service_py/slow_server.py"
        ```

??? example "blocking_client 程式（錯誤示範）"

    === "C++"

        ```cpp title="service_cpp/src/blocking_client.cpp"
        --8<-- "tutorial_ws/src/ch03_service/service_cpp/src/blocking_client.cpp"
        ```

    === "Python"

        ```python title="service_py/service_py/blocking_client.py"
        --8<-- "tutorial_ws/src/ch03_service/service_py/service_py/blocking_client.py"
        ```

??? example "async_client 程式（正確寫法）"

    === "C++"

        ```cpp title="service_cpp/src/async_client.cpp"
        --8<-- "tutorial_ws/src/ch03_service/service_cpp/src/async_client.cpp"
        ```

    === "Python"

        ```python title="service_py/service_py/async_client.py"
        --8<-- "tutorial_ws/src/ch03_service/service_py/service_py/async_client.py"
        ```

### 跑跑看

開兩個 terminal（都要 `source install/setup.bash`）。

1. **Terminal 1** 先開 `slow_server`：

    === "C++"

        ```bash
        ros2 run service_cpp slow_server
        ```

    === "Python"

        ```bash
        ros2 run service_py slow_server
        ```

2. **Terminal 2** 跑錯誤示範 `blocking_client`。印出 `calling...` 之後，`heartbeat` 就停了，整個 node 再也不會動：

    === "C++"

        ```bash
        ros2 run service_cpp blocking_client
        ```

    === "Python"

        ```bash
        ros2 run service_py blocking_client
        ```

    Terminal 2 會印出（省略時間戳記）：

    ```
    [INFO] [blocking_client]: heartbeat
    [INFO] [blocking_client]: heartbeat
    [INFO] [blocking_client]: heartbeat
    [INFO] [blocking_client]: heartbeat
    [INFO] [blocking_client]: heartbeat
    [INFO] [blocking_client]: calling...
    ```

    卡住之後，Python 版按 Ctrl+C 可以結束；**C++ 版按 Ctrl+C 關不掉**（它卡在 `future.wait()` 裡），要按 **Ctrl+\\** 強制結束。

3. **Terminal 2** 改跑正確寫法 `async_client`。送出 request 後，等回覆的 2 秒內 `heartbeat` 照常印，2 秒後收到結果：

    === "C++"

        ```bash
        ros2 run service_cpp async_client
        ```

    === "Python"

        ```bash
        ros2 run service_py async_client
        ```

    Terminal 2 會印出（省略時間戳記）：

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

記住一個原則：**callback 裡不要等待**（不要等 future、不要呼叫 `spin_until_future_complete`、不要 `sleep`）。送出 request 就 return，結果交給 callback 處理。另一個辦法是用多執行緒，見下一節。

## Executor 與 Callback Group

### 觀念

程式裡呼叫 `spin` 時，背後負責排程並執行 callback 的物件叫 **executor**（執行器）。

- **SingleThreadedExecutor**（單執行緒執行器）：`spin(node)` 預設用的就是它。所有 callback 排成一隊，一次跑一個；只要一個 callback 卡住，整個 node 就停了。
- **MultiThreadedExecutor**（多執行緒執行器）：有多條執行緒，可以同時跑多個 callback。

不過，只換成 `MultiThreadedExecutor` 還不夠。我們還要用 **callback group**（callback 群組）告訴 executor，哪些 callback 可以同時跑、哪些不行：

| Callback group | 同一個 group 內的 callback |
|---|---|
| `MutuallyExclusive`（互斥，預設） | 一次只跑一個 |
| `Reentrant`（可重入） | 可以同時跑（包含同一個 callback 同時跑好幾份） |

如果沒有特別指定，一個 node 裡所有 callback 都會被放進**同一個** `MutuallyExclusive` group。也就是說，就算換成 `MultiThreadedExecutor`，沒有把 callback 分組的話，還是一次只跑一個。

建立 callback group 並指定給 timer、client 或 subscription 的寫法：

=== "C++"

    用 `create_callback_group(rclcpp::CallbackGroupType::MutuallyExclusive)`（或 `Reentrant`）建立，再當作最後一個參數傳進去。

    注意：group 一定要存成**成員變數**。node 內部只保留 `weak_ptr`；如果把 group 存在 constructor 的區域變數裡，離開 constructor 就被釋放，裡面的 timer 和 client 再也不會執行，而且不會報錯。

=== "Python"

    建立 `MutuallyExclusiveCallbackGroup()` 或 `ReentrantCallbackGroup()`，在 `create_timer`、`create_client`、`create_subscription` 時傳入 `callback_group=` 參數。

### 用 callback group 讓 blocking client 能動

上一節的 `blocking_client` 會卡死，是因為「等回覆的 timer callback」和「接收回覆的 client」在同一個 group、共用同一條執行緒。只要把它們放進不同的 group，再換成 `MultiThreadedExecutor`，就能同時執行。

![多執行緒加 callback group：等待只佔一條執行緒](assets/ch03/callback_groups.svg)

另外，在 callback 裡等回覆時，不要用會永久卡住的寫法。每 0.1 秒檢查一次 `rclcpp::ok()`（Python 是 `rclpy.ok()`）：按 Ctrl+C 時 ROS 會關閉，等待中的執行緒看到狀態改變就會停下來，程式才關得掉。

package 裡已經附好現成的 `groups_client`：

??? example "groups_client 程式"

    === "C++"

        ```cpp title="service_cpp/src/groups_client.cpp"
        --8<-- "tutorial_ws/src/ch03_service/service_cpp/src/groups_client.cpp"
        ```

    === "Python"

        ```python title="service_py/service_py/groups_client.py"
        --8<-- "tutorial_ws/src/ch03_service/service_py/service_py/groups_client.py"
        ```

### 跑跑看

Terminal 1 保持執行上一節的 `slow_server`，Terminal 2 執行 `groups_client`：

=== "C++"

    ```bash
    ros2 run service_cpp groups_client
    ```

=== "Python"

    ```bash
    ros2 run service_py groups_client
    ```

印出 `calling...` 之後，`heartbeat` 照常印，2 秒後拿到結果（省略時間戳記）：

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

### 想一想

- 如果把 `ask` timer 和 `client` 放進同一個 `MutuallyExclusive` group，會發生什麼事？
- 用多執行緒時，兩個 callback 同時修改同一個變數（例如機器人的狀態）會怎樣？要怎麼保護？（C++ 用 `std::mutex`，Python 用 `threading.Lock`）
- 上一節的非同步寫法和這一節的多執行緒寫法，各有什麼好處？

## 試試看

1. 先開 client，過幾秒再開 server。client 會先一直等，server 一出現就拿到答案：
   ```
   [INFO] [add_two_ints_client]: waiting for service...
   [INFO] [add_two_ints_client]: waiting for service...
   [INFO] [add_two_ints_client]: 3 + 7 = 10
   ```
2. server 執行時，不用寫 client，直接用指令問它：
   ```bash
   ros2 service call /add_two_ints example_interfaces/srv/AddTwoInts "{a: 1, b: 2}"
   ```
   ```
   requester: making request: example_interfaces.srv.AddTwoInts_Request(a=1, b=2)

   response:
   example_interfaces.srv.AddTwoInts_Response(sum=3)
   ```
3. Python 的 server 配 C++ 的 client，收得到答案嗎？
   收得到：和 topic 一樣，service 只看名稱和型別，不管 node 是用什麼語言寫的。

## 解答

先自己寫，卡住再看。

??? success "解答"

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
