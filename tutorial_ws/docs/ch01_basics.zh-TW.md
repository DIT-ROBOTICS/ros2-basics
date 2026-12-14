# 第 1 章：ROS 2 基本：node 與 package

這一章分三段：先看 ROS 2 在做什麼，再寫第一個 node，最後自己建一個 package，把 node 裝進去。

## ROS 2 在做什麼

### 一台機器人同時要做很多事

想想一台會自己跑的機器人，它同時在：

- 讀感測器：LiDAR 掃描周圍、IMU 量轉了多少、輪子的 encoder 量跑了多遠
- 算出自己在哪裡
- 規劃要怎麼走到目標
- 控制馬達

這些事全部寫在同一個程式裡，程式會變得又大又亂：改一個地方可能弄壞別的地方，也很難分給好幾個人一起寫。

### 一件事一個 node

ROS 2 的做法是：每件事寫成一個獨立的小程式，叫做 **node**。node 各自執行，需要的資料就向別的 node 拿。

```mermaid
graph LR
  lidar([LiDAR node]) -- 掃描資料 --> loc([定位 node])
  loc -- 機器人位置 --> nav([導航 node])
  main([主程式 node]) -- 目標點 --> nav
  nav -- 速度指令 --> chassis([底盤 node])
```

每個圓角框是一個 node，每個箭頭是一筆在 node 之間傳的資料。這樣分開的好處：

- 一個人負責一個 node，互不干擾。
- 換一顆 LiDAR，只要換 LiDAR node，其他 node 不用改。
- C++ 寫的 node 和 Python 寫的 node 可以直接互傳資料。
- 很多 node 別人已經寫好了（例如導航、畫面顯示），裝起來就能用。

### node 之間怎麼傳資料

ROS 2 有三種主要的傳法，接下來幾章會一個一個學：

| 傳法 | 像什麼 | 機器人上的例子 | 第幾章 |
|---|---|---|---|
| topic | 廣播：一直送，誰想聽誰聽 | LiDAR 每秒送好幾次掃描資料 | 第 2 章 |
| service | 問答：問一次，答一次 | 比賽開始時，問要用哪一套策略 | 第 3 章 |
| action | 交辦任務：做很久，中間會回報進度 | 叫導航開到某個點，途中回報還剩多遠 | 第 4 章 |

這一章先不傳資料，只寫一個自己會動的 node。

!!! note "ROS 1 和 ROS 2"

    你可能會在網路上或社團舊資料裡看到 ROS 1（例如 `rosrun`、`catkin_make`）。ROS 1 和 ROS 2 是兩套不同的系統，指令和程式寫法都不一樣，不能混用。這份教學全部用 ROS 2 Humble。

## 開啟環境

ROS 2 裝在一個 Docker container 裡（Docker 課教過）。這份教學的 `docker/` 資料夾就是 Docker 課的 Dockerfile 和 docker-compose，你只要照下面做。

下面的指令在你電腦的 terminal 打：Windows 用 PowerShell，macOS、Linux 用 Terminal。

第一次：下載教學的檔案，再建立並啟動 container（會下載 ROS 2 的 image，要等一段時間）：

```bash
git clone https://github.com/DIT-ROBOTICS/ros2-basics.git
cd ros2-basics/docker
docker compose up -d --build
```

每次要開一個 terminal，都在 `ros2-basics/docker` 資料夾裡執行：

```bash
docker compose exec ros2 bash
```

進去之後就在 container 裡的 `~/tutorial_ws`，ROS 2 也已經設定好了。這個資料夾就是你電腦上的 `ros2-basics/tutorial_ws`：在 VS Code 打開它改檔案，container 裡馬上看得到。

用完後停掉 container，下次再開：

```bash
docker compose stop    # 停掉
docker compose start   # 下次再開，不用重新下載
```

## Terminal 基本

**terminal**（終端機）是一個打字下指令的視窗。這份教學幾乎每一步都在 terminal 裡做。

terminal 裡負責讀懂並執行你的指令的程式叫 **shell**。Windows 的 PowerShell 是一種 shell；`docker compose exec ros2 bash` 進到的 container 裡用的是 Linux 的 **bash**。這一節和之後的指令都在 container 的 bash 裡打。打完一行指令按 Enter，bash 就執行它。

一行指令由空格分成幾段：

```bash
ls -la ~/tutorial_ws
```

- `ls`：**指令**，要做什麼（列出資料夾內容）。
- `-la`：**選項**（option），`-` 開頭，調整指令的做法（`-l` 詳細、`-a` 含隱藏檔）。
- `~/tutorial_ws`：**引數**（argument），指令要處理的對象。

選項和引數合稱 **args**。指令名稱和每個 arg 之間都要有空格，大小寫也要對。

### 常用 Linux 指令

| 指令 | 做什麼 |
|---|---|
| `pwd` | 印出現在所在的資料夾（**p**rint **w**orking **d**irectory） |
| `ls`、`ls -la` | 列出資料夾裡的東西。`-l` 顯示詳細資訊，`-a` 連隱藏檔一起列 |
| `cd 路徑`、`cd ..`、`cd ~` | 切換資料夾。`..` 是上一層，`~` 是家目錄 |
| `mkdir 名稱`、`mkdir -p a/b/c` | 建立資料夾。`-p` 一次建立好幾層 |
| `cp 檔案A 檔案B`、`cp -r 資料夾A 資料夾B` | 複製。複製資料夾要加 `-r` |
| `mv 舊名 新名` | 移動或改名 |
| `rm 檔案`、`rm -r 資料夾` | 刪除。刪資料夾要加 `-r`，刪掉就救不回來 |
| `cat 檔案` | 印出檔案內容，適合短的檔案 |
| `less 檔案` | 一頁一頁看檔案，適合長的檔案，按 `q` 離開 |
| `clear` | 清空 terminal 畫面 |

### 按鍵和程序

| 按鍵或指令 | 做什麼 |
|---|---|
| `Tab` | 自動補完指令或路徑，例如輸入 `source /o` 再按 `Tab`。有好幾個可能時，按兩下 `Tab` 列出來 |
| Ctrl+C | 結束正在執行的程式 |
| Ctrl+Z | **暫停**程式，不是結束：它還在背景佔著。用 `jobs` 看，`kill %1` 結束第 1 個 |
| `ps`、`kill <PID>` | 列出正在執行的程式和它的編號（PID），再用編號結束它 |

## 第 1 部分：第一個 node

目標：寫一個每秒印一次 `hello N` 的 node。

### 這個 node 怎麼運作

一個 node 程式的 `main` 都是這四步：

1. **初始化 ROS 2**：每個 node 程式一開始都要做。
2. **建立 node**：給它一個名字，這裡叫 `hello`。
3. **spin**：讓 node 開始「等事情發生」，直到你按 Ctrl+C。
4. **收尾**：關掉 ROS 2。

第 3 步是重點。node 大部分的時間都在等：等時間到、等資料進來。事情發生時，spin 就去呼叫你事先指定的函式。這種「事情發生時才被呼叫」的函式叫 **callback**。

這個 node 要等的事情是「過了 1 秒」，所以用一個 **timer**：

- timer 每隔固定時間觸發一次，就像鬧鐘。
- 每次觸發，spin 就呼叫一次你的 callback。
- 你的 callback 把數字加 1，再用 **logger** 印出 `hello N`。logger 就是 ROS 2 版的 `printf`：印出來的每一行會帶著 node 的名字。

### 程式的結構

ROS 2 的 node 程式幾乎都長這樣：寫一個 class，**繼承** ROS 2 的 `Node`。

- **繼承 `Node`**：你的 class 就是一個 node，直接拿到 `Node` 已經寫好的功能，例如 `create_timer`、`get_logger`，之後的章節還有 `create_publisher`、`create_service`。
- **constructor**（建構子）：node 建立時執行一次。在這裡給 node 取名字，並建立它要用的東西（timer、publisher……）。
- **成員函式**：callback 寫在這裡。
- **成員變數**：要一直留著的東西，例如 timer 和計數用的 `count`。
- **`main`**：上面那四步，在第 2 步建立這個 class 的物件。

=== "C++"

    ```cpp
    class Hello : public rclcpp::Node      // 繼承 Node
    {
    public:
      Hello() : Node("hello")              // constructor：node 名字
      {
        // 建立 timer、publisher……
      }

    private:
      void on_timer() { /* callback */ }   // 成員函式
      rclcpp::TimerBase::SharedPtr timer_; // 成員變數
      int count_ = 0;
    };

    int main(int argc, char ** argv)
    {
      rclcpp::init(argc, argv);              // 1. 初始化
      auto node = std::make_shared<Hello>(); // 2. 建立 node
      rclcpp::spin(node);                    // 3. spin
      rclcpp::shutdown();                    // 4. 收尾
    }
    ```

=== "Python"

    ```python
    class Hello(Node):                     # 繼承 Node
        def __init__(self):                # constructor
            super().__init__('hello')      # node 名字
            self.count = 0                 # 成員變數
            # 建立 timer、publisher……

        def on_timer(self):                # 成員函式：callback
            ...

    def main():
        rclpy.init()                       # 1. 初始化
        node = Hello()                     # 2. 建立 node
        rclpy.spin(node)                   # 3. spin
        rclpy.shutdown()                   # 4. 收尾
    ```

之後每一章的 node 都是這個樣子，只是 constructor 裡建立的東西不同。

### 你要做的

| 檔案 | 你要做的 |
|---|---|
| `src/ch01_basics/hello_cpp/src/hello.cpp` | `TODO 1`：建立 timer。`TODO 2`：在 callback 裡計數並印出 |
| `src/ch01_basics/hello_py/hello_py/hello.py` | 同上，Python 版 |

`CMakeLists.txt`、`package.xml`、`setup.py` 已經寫好，先不用動，第 2 部分再解釋。

### 程式

打開檔案，照著 `TODO` 上面的註解寫。每個 `TODO` 的註解會告訴你要用到的名詞和寫法。

??? example "檔案一開始的樣子"

    === "C++"

        ```cpp title="hello_cpp/src/hello.cpp"
        --8<-- "tutorial_ws/src/ch01_basics/hello_cpp/src/hello.cpp"
        ```

    === "Python"

        ```python title="hello_py/hello_py/hello.py"
        --8<-- "tutorial_ws/src/ch01_basics/hello_py/hello_py/hello.py"
        ```

### 編譯、執行

```bash
cd ~/tutorial_ws
colcon build --symlink-install --packages-select hello_cpp hello_py
source install/setup.bash
ros2 run hello_cpp hello
```

寫完 `TODO` 應該看到下面這樣（按 Ctrl+C 停止；每行其實還有一個時間戳記，這裡省略）：

```
[INFO] [hello]: node started
[INFO] [hello]: hello 1
[INFO] [hello]: hello 2
[INFO] [hello]: hello 3
```

`[hello]` 是 node 的名字。Python 版用 `ros2 run hello_py hello`，輸出一樣。

### 試試看

1. node 執行時，開另一個 terminal（記得先 `source install/setup.bash`），輸入 `ros2 node list`，會看到 `/hello`。
2. 把 `main` 裡 `rclcpp::spin(node);` 那行註解掉，重新 build 再執行。會發生什麼事？為什麼？

??? note "第 2 題的答案"

    只印出 `node started`，程式就立刻結束了，`hello 1` 一行都沒有。timer 雖然建好了，但沒有 spin，就沒有人在「等時間到」，callback 永遠不會被呼叫，`main` 就直接往下執行到結束。

### 解答

先自己寫，卡住再看。

??? success "解答"

    === "C++"

        ```cpp title="hello_cpp/src/hello.cpp"
        --8<-- "tutorial_ws_solution/src/ch01_basics/hello_cpp/src/hello.cpp"
        ```

    === "Python"

        ```python title="hello_py/hello_py/hello.py"
        --8<-- "tutorial_ws_solution/src/ch01_basics/hello_py/hello_py/hello.py"
        ```

## 第 2 部分：自己建一個 package

第 1 部分的 package 是我們先幫你建好的。這一部分你從零自己建一個，把剛寫好的 `hello` 搬進去。
做過一次，你就看得懂之後每一章的 `CMakeLists.txt`、`package.xml` 和 `setup.py` 在做什麼。

### 先認識名詞

- **package**：ROS 2 程式的最小發布單位，一個資料夾，裡面有：
    - 程式碼
    - `package.xml`：package 的名字、依賴哪些其他 package
    - `CMakeLists.txt`（C++）或 `setup.py`（Python）：怎麼編譯、裝到哪裡
- **workspace**：放很多 package 的資料夾。原始碼都放在 `src/` 底下。
- **colcon build**：編譯 workspace 裡的 package，產生三個資料夾：`build/`（編譯的中間檔）、`install/`（編好的程式）、`log/`。
- **source install/setup.bash**：告訴這個 terminal「`install/` 裡有哪些 package」。沒做的話，`ros2 run` 找不到你的 package。

### C++

#### 1. 建立 package

```bash
cd ~/tutorial_ws/src/ch01_basics
ros2 pkg create --build-type ament_cmake my_hello_cpp --dependencies rclcpp
```

- `--build-type ament_cmake`：C++ package
- `--dependencies rclcpp`：這個 package 會用到 `rclcpp`，它會自動幫你寫進 `package.xml` 和 `CMakeLists.txt`

#### 2. 放進程式

把第 1 部分寫好的 `hello.cpp` 複製進來：

```bash
cp hello_cpp/src/hello.cpp my_hello_cpp/src/
```

#### 3. 在 CMakeLists.txt 加三行

打開 `my_hello_cpp/CMakeLists.txt`，在最後的 `ament_package()` **前面**加上：

```cmake
--8<-- "tutorial_ws_solution/src/ch01_basics/my_hello_cpp/CMakeLists.txt:24:26"
```

| 這一行 | 意思 |
|---|---|
| `add_executable(hello src/hello.cpp)` | 把 `src/hello.cpp` 編譯成一個叫 `hello` 的執行檔 |
| `ament_target_dependencies(hello rclcpp)` | `hello` 要用到 `rclcpp`，編譯時去找它的 header 和 library |
| `install(TARGETS hello DESTINATION lib/${PROJECT_NAME})` | 把 `hello` 裝到 `install/` 裡，`ros2 run` 才找得到 |

檔案裡其他自動產生的部分不用動：

- `add_compile_options(-Wall -Wextra -Wpedantic)`：讓編譯器多報一些警告
- `find_package(rclcpp REQUIRED)`：找到 `rclcpp` 這個 package
- `if(BUILD_TESTING) ... endif()`：自動檢查程式風格，這份教學用不到

#### 4. 編譯、執行

```bash
cd ~/tutorial_ws
colcon build --symlink-install --packages-select my_hello_cpp
source install/setup.bash
ros2 run my_hello_cpp hello
```

輸出應該和第 1 部分一樣。

### Python

#### 1. 建立 package

```bash
cd ~/tutorial_ws/src/ch01_basics
ros2 pkg create --build-type ament_python my_hello_py --dependencies rclpy
```

#### 2. 放進程式

Python 程式放在和 package 同名的子資料夾裡：

```bash
cp hello_py/hello_py/hello.py my_hello_py/my_hello_py/
```

#### 3. 在 setup.py 加一行

打開 `my_hello_py/setup.py`，在 `console_scripts` 裡加一行：

```python
--8<-- "tutorial_ws_solution/src/ch01_basics/my_hello_py/setup.py:25:29"
```

意思是：建立一個叫 `hello` 的執行檔，執行時呼叫 `my_hello_py/hello.py` 裡的 `main()`。

#### 4. 編譯、執行

```bash
cd ~/tutorial_ws
colcon build --symlink-install --packages-select my_hello_py
source install/setup.bash
ros2 run my_hello_py hello
```

### 對照一下

打開 `src/ch01_basics/hello_cpp/CMakeLists.txt` 和 `src/ch02_topic/topic_cpp/CMakeLists.txt`，你會看到一樣的三行，只是每個 node 各一組。
之後每一章都是這樣：package 我們先建好，你專心寫 node。想自己多加一個 node 時，就照這一部分加上那三行（或 `setup.py` 的那一行）。

### 常見錯誤

下面的錯誤訊息都是實際做錯一步時看到的：

| 你看到 | 原因 | 怎麼修 |
|---|---|---|
| `Package 'my_hello_cpp' not found` | 這個 terminal 沒有 `source install/setup.bash`（每開一個新 terminal 都要） | `source install/setup.bash` |
| `No executable found` | 少了 `add_executable` 或 `install`（Python：少了 `console_scripts` 那行），或改完沒重新 build | 補上，重新 `colcon build` |
| `fatal error: rclcpp/rclcpp.hpp: No such file or directory` | 少了 `ament_target_dependencies(hello rclcpp)` | 補上，重新 `colcon build` |

### 解答

repo 的 `solution` 分支裡，`tutorial_ws/src/ch01_basics/` 的 `my_hello_cpp`、`my_hello_py`，就是 `ros2 pkg create` 產生、再加上這一部分改動的樣子。先自己做，卡住再對照。

## 這一章的 ROS 2 指令

這一章用到的 ROS 2 指令，之後忘了可以回來查。

| 指令 | 做什麼 |
|---|---|
| `colcon build` | 編譯，要在 workspace（`~/tutorial_ws`）裡執行 |
| `source install/setup.bash` | 讓這個 terminal 找得到剛編譯好的 package，每開一個新 terminal 都要做 |
| `ros2 run <package> <執行檔>` | 執行一個 node |
| `ros2 pkg create <名稱> --build-type ament_cmake` | 建立 package，要在 `src/` 裡執行 |
| `ros2 node list` | 列出正在執行的 node |
| `ros2 --help` | 看 `ros2` 有哪些指令 |
