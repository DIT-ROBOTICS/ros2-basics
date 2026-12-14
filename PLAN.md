# ROS 2 基礎教學：今年的課程規劃

去年的教學在 Notion，今年搬到這個 repo，做成網站（中文 + English）。這份文件整理：

1. 課程安排
2. 章節內容
3. 去年的 Notion 頁面搬到哪裡
4. 第 2、3 章和去年的差別
5. 作業的新想法：指令練習
6. 已經決定的
7. 還要決定的事

## 1. 課程安排（10 堂）

| 堂 | 主題 | 在哪裡 | 狀態 |
|---|---|---|---|
| 1 | VS Code + C++ 補充（+ Eurobot 介紹） | 共用課程（Notion） | 不變 |
| 2 | Git | 共用課程（Notion），不在這個 repo | 不變 |
| 3 | OOP | Notion | 不變 |
| 4 | Docker & ROS 2 基本 | Docker 課在 Notion；ROS 2 部分是 **第 1 章** | 第 1 章完成 |
| 5 | Publisher & Subscriber | **第 2 章** Topic | 完成 |
| 6 | Service | **第 3 章** Service | 完成 |
| 7 | 自定義 msg、action 概念 | **第 4 章** | 未搬 |
| 8 | Parameter & launch | **第 5 章** | 未搬 |
| 9 | TF、rviz | **第 6 章** | 未搬 |
| 10 | Bag、rqt、foxglove | **第 7 章** | 未搬 |

Git、VS Code + C++ 也給不做 ROS 的社員上，所以不在這裡，內容也不提 ROS。
一堂課一章。

## 2. 章節

「延伸閱讀」放在同一頁的最後，上課不一定會講。

| 章 | 內容 |
|---|---|
| 第 1 章 ROS 2 基本 | ROS 2 在做什麼（node、topic/service/action 預告）、開啟環境（`docker/`）、第一個 node（logger、timer、spin）、程式的結構、自己建一個 package、Linux & ROS 2 常用指令 |
| 第 2 章 Topic | 什麼是 topic、常見 message、talker / listener（`test_topic`）、`ros2 topic` 指令、QoS |
| 第 3 章 Service | 什麼是 service、用 turtlesim 玩 service、自己寫 server / client（AddTwoInts）、Executor 與 Callback Group |
| 第 4 章 自定義 interface、Action | 自己寫 `.msg`、`.srv`，action 的概念和使用 |
| 第 5 章 Parameter、Launch | `ros2 param`、在 node 裡用 parameter、YAML、use_sim_time、launch 檔、launch arguments |
| 第 6 章 TF、rviz | TF 名詞、資料型態、實作、rqt_tf_tree、tf2_echo、rviz；延伸閱讀：Gazebo |
| 第 7 章 工具 | ros2 bag、rqt、foxglove、除錯常用指令；延伸閱讀：用程式讀 bag |
| 作業 | 作業及小專題（去年 Day N 的編號要改成今年的堂數） |

## 3. 去年 → 今年

| 去年的 Notion 頁面（或其中一段） | 今年 |
|---|---|
| 雜談：ROS、Node、通訊機制、Eurobot 怎麼用 | 第 1 章「ROS 2 在做什麼」 |
| 雜談：ROS 1 vs ROS 2、DDS/QoS、executor、lifecycle | 不放（太進階） |
| ROS2 workspace 架構 | 第 1 章第 2 部分 |
| ROS2 編譯、執行與程式初探 | 第 1 章第 1 部分 |
| Linux & ROS2 常用指令 | 第 1 章 |
| Docker（3 頁） | 維持獨立的 Docker 課；repo 的 `docker/` 用的就是 Docker 課的 Dockerfile 和 docker-compose |
| Topic：什麼是 Topic、實作、監控工具 | 第 2 章 |
| Topic：`.msg` 的欄位與常數 | 第 4 章 |
| Topic：QoS | 第 2 章 |
| Topic：Turtlesim | 不放（turtlesim 在第 3 章） |
| Service：什麼是 Service、Turtlesim、實作 | 第 3 章 |
| Service：interfaces（自定義 `.srv`） | 第 4 章 |
| Service：Executor、Callback Group | 第 3 章 |
| Message | 第 4 章 |
| Action 通訊 | 第 4 章 |
| Parameter：指令、在 node 中使用、YAML | 第 5 章 |
| Parameter：use_sim_time 與 /clock | 第 5 章 |
| Launch | 第 5 章 |
| TF | 第 6 章 |
| ROS2 tools：Rviz | 第 6 章 |
| ROS2 tools：Gazebo | 第 6 章，延伸閱讀 |
| ROS2 tools：ros2 bag、rqt plugin、foxglove、除錯常用指令 | 第 7 章 |
| ROS2 tools：用程式讀 bag | 第 7 章，延伸閱讀 |
| 作業及小專題 | 作業頁 |

### 去年補充的段落（A–J）

去年另外補寫、貼進 Notion 的段落（[ROS 2 Tutorial Additions](https://claude.ai/artifact/5zmfRyuBbGNqxdTpf653dt)，講師如果不熟要先學會！
(或是有東西想刪掉可以提)

| 段落 | 去年貼在 | 今年 | 狀態 |
|---|---|---|---|
| A. QoS | Topic | 第 2 章 | 完成（`qos_demo`） |
| B. 在 callback 裡呼叫 service | Service 通訊 | 第 3 章 | 完成（`slow_server`、`blocking_client`、`async_client`，附圖） |
| C. Python Action Client | Action 通訊 | 第 4 章 | 未搬 |
| D. use_sim_time 與 /clock | Parameter | 第 5 章 | 未搬 |
| E. Include 其他 launch 檔並傳遞參數 | Launch | 第 5 章 | 未搬 |
| F. Executor 與 Callback Group | Service 通訊 | 第 3 章 | 完成（`groups_client`，附圖） |
| G. 除錯常用指令 | ROS2 tools | 第 7 章 | 未搬 |
| H. 用程式讀 bag | ROS2 tools | 第 7 章，延伸閱讀 | 未搬 |
| I. 社團慣例：檔名與參數檔 | （沒貼進 Notion） | 不放 | |
| J. `.msg` 檔的格式：欄位與常數 | Topic | 第 4 章 | 未搬 |

搬的時候，程式要像第 2、3 章一樣放進該章的 package（現成的示範程式，沒有 `TODO`），註解改成英文，輸出重新實際跑一次。

## 4. 第 2、3 章和去年的差別

### 兩章都一樣的改變

| | 去年 | 今年 |
|---|---|---|
| package | 自己用 `ros2 pkg create` 建 | 已經建好在 `tutorial_ws/src/`（第 1 章第 2 部分會教怎麼自己建） |
| 程式 | 從頁面複製整份程式 | 檔案已經寫好一部分，自己填 `TODO`(上課時邊教邊填) |
| 解答 | 就是頁面上的程式 | 放在 `tutorial_ws_solution/`，和題目同路徑，git diff 就看得到要寫的部分 |
| C++ / Python | 分成兩大段，各自從頭講一次 | 同一個步驟用分頁切換 C++ / Python |
| workspace | `~/ros2_ws` | repo 裡的 `tutorial_ws`（container 裡的 `~/tutorial_ws`） |
| 頁面上的輸出 | 手動貼上 | 都是真的執行結果；所有程式由 `verify/check_tutorial_ws.sh` 自動編譯、執行 |
| 多出來的 | | 每章有「試試看」：做完後自己動手驗證的小題目 |

### 第 2 章 Topic

- **保留：** talker / listener、`test_topic`、`std_msgs/msg/String`、每 0.5 秒送一次。
- **保留但移到「試試看」：** `ros2 topic list`、`echo`、`info`。
- **還沒搬（要補回）：** 「什麼是 Topic」「常見 Message」兩段，`ros2 topic pub`、`hz`。
  這一章是在拿到 Notion 匯出之前、只根據去年的程式寫的，所以少了這些內容。
- **移走：** `.msg` 欄位與常數 → 第 4 章；Turtlesim → 不放。
- **今年加入：** QoS（去年 Topic 頁的 QoS 段）。

### 第 3 章 Service

- **保留：** 什麼是 service、service 和 topic 的比較表、turtlesim、AddTwoInts 的 server / client。
- **改寫：** service 指令改成用 turtlesim 一步一步帶（`list` → `type` → `interface show` → `call /spawn`），輸出都是真的。
- **新增：** 「試試看」：先開 client 再開 server、用 `ros2 service call` 呼叫自己的 server、Python server 配 C++ client。
- **移走：** 自定義 `.srv`（interfaces）→ 第 4 章；
- **今年加入：** Executor、Callback Group（去年 Service 頁的那一段）。

## 5. 作業的新想法：指令練習

一組練習題，每題都要用對 terminal 指令才解得開，像一個小型的「ROS 2 密室逃脫」。這是**練習**，不評分。

- **怎麼練：** `./hw start N` 開始一題，題目在自己的資料夾 `taskN/` 裡。卡住了用 `./hw hint N`，提示一個比一個直接，最後一個直接給指令。做完用 `./hw check N` 檢查（需要答案的題目：`./hw check N <答案>`）。
- **怎麼檢查：** 不檢查打了什麼指令，而是檢查「只有用對指令才拿得到」的結果：一組密碼、做出指定的檔案或資料夾。每次開始一題，密碼都是隨機的。
- **重來和清理：** 開始新的一題時，其他題的資料夾會自動清掉（做完的題目還是算完成）。`./hw reset N` 單題重來，`./hw reset` 全部重來。

每章可以出的題目：

| 章 | 題目 | 要用的指令 |
|---|---|---|
| 第 1 章 | 編譯並執行給好的 package，node 會印出一組密碼 | `colcon build`、`source`、`ros2 run` |
| 第 2 章 | 有個 node 在一個不知道名字的 topic 上發資料：找出 topic 名稱、型別、頻率 | `ros2 topic list / info / hz / echo` |
| 第 3 章 | 一個 service 只有收到正確的 request 才回密碼 | `ros2 service list / type`、`interface show`、`call` |
| 第 5 章 | 一個 node 要把 parameter 設對才會印出密碼 | `ros2 param list / set` |
| 第 7 章 | 回答一個 bag 檔的問題（多長、有哪些 topic、幾筆 message） | `ros2 bag info / play` |

**Demo：** `homework_demo/` 是一個只用 Linux 指令的小練習，7 題：`mkdir -p`、`cp`、`mv`、`ls -a`、`wc`、`grep`、`chmod`。可以在會議上直接試：`cd homework_demo && ./hw`。ROS 的題目可以用同樣的方式加進去。

要討論的問題放在第 7 節。

## 6. 已經決定的

- **Repo：** 開新的 `DIT-ROBOTICS/ros2-basics`。分支：`main`（給學生的練習）、`solution`（解答）、`dev`（所有的工作，pull request 開到這裡）。怎麼參與寫在 `CONTRIBUTING.md`。
- **網站：** 每次 `dev` 更新，GitHub Action 自動重新產生網站：https://dit-robotics.github.io/ros2-basics/

## 7. 待決定

1. **去年的 `Winter-Tutorial`：** 留一句話指到新的 repo，然後 archive？
2. **指令練習**（第 5 節）：要不要出 ROS 的題目？學生用自己電腦的 Docker
3. 要不要移 docker 到這裡
4. 分工：去notion的會議記錄
