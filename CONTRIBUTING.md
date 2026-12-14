# 參與這份教學

這是 DIT Robotics 的 ROS 2 基礎教學。歡迎一起改：找錯字、補說明、出練習題、寫新的一章。

## 分支

| 分支 | 是什麼 |
|---|---|
| `dev` | 所有的工作都在這裡：程式、解答、網站的頁面、檢查用的腳本。**pull request 請開到 `dev`。** |
| `main` | 給學生的練習（有 `TODO` 的程式），由 `verify/release.sh` 從 `dev` 產生，不要直接改 |
| `solution` | `main` 加上解答，也是由 `verify/release.sh` 產生 |

網站（https://dit-robotics.github.io/ros2-basics/）在 `dev` 每次更新時自動重新產生。

### 開自己的分支

- **`dev` 只由維護者管理。** 不要直接 push 到 `dev`，改動都要經過 pull request，由維護者 merge。
- **從 `dev` 開分支：**

    ```bash
    git switch dev
    git pull
    git switch -c lin/ch04_interface
    ```

- **分支名稱：`姓氏英文/章節名稱`**，全部小寫。章節名稱用網站頁面的檔名（不含 `.md`），例如：
    - `lin/ch04_interface`
    - `chen/ch05_param_launch`
    - `wang/homework`
- 做完後 push 你的分支，開 pull request 到 `dev`。


## 資料夾

| 路徑 | 是什麼 |
|---|---|
| `tutorial_ws/src/chNN_*/` | 每章的練習 package，C++ 和 Python 各一個，程式裡有 `TODO` |
| `tutorial_ws_solution/src/` | 同樣的路徑，只把 `TODO` 換成答案 |
| `tutorial_ws/docs/` | 網站的頁面：`chNN_x.md`（English）、`chNN_x.zh-TW.md`（繁中） |
| `docker/` | 學生用的 ROS 2 環境（Docker 課的 Dockerfile 和 docker-compose） |
| `homework_demo/` | Terminal 指令練習（`./hw`） |
| `verify/` | 檢查用的腳本（見下面） |
| `PLAN.md` | 今年的課程規劃 |

## 一章是怎麼組成的

- **練習（`tutorial_ws/src/`）：**
    - 每個 node 在 `TODO` 還沒寫之前，就要能編譯、能執行，而且沒有 warning（`colcon build` 會編譯所有 package，一個檔案壞掉，每一章都不能用）。
    - 每個 `TODO` 的註解要教它需要的東西：先講名詞，再給寫法的樣子，例如 `publisher_ = create_publisher<type>("topic_name", queue_size);`。
    - 前面章節教過的部分直接寫好，不要再當成 `TODO`，並用註解指回那一章。
    - 每章一個 package 一種語言：`src/chNN_<主題>/<名字>_cpp`、`<名字>_py`。用一般的 `ament_cmake`，每個執行檔手動列出來，不用 `ament_cmake_auto` 或 glob。
- **解答（`tutorial_ws_solution/src/`）：** 路徑一樣，只把 `TODO` 換掉。這樣 diff 剛好就是學生要寫的部分。
- **頁面（`tutorial_ws/docs/`）：** 目標、檔案和 `TODO` 的表格、編譯和執行的指令、應該看到的輸出、「試試看」、解答。程式用 `--8<--` 直接從 `src/` 的檔案拉進來，不要複製貼上。

## 寫法

- **從零教起。** 讀者是新社員。每個名詞先解釋再使用，一段只講一件事，從熟悉的例子開始。寧可少，不要多。
- **先 C++，再 Python。** 每個 node 兩種語言都有，檔案和 `TODO` 一一對應。
- **中英文都要改。** 每一頁有兩個檔案（`.md` 和 `.zh-TW.md`），改一個就要改另一個。
- **中文：** 台灣用語、全形標點，ROS 的名詞（node、topic……）用英文。
- **程式註解：** 簡單的英文、半形標點。同一個註解在練習和解答裡要一字不差。
- **輸出都要是真的。** 頁面上的每一段輸出，都要是真的執行結果（可以拿掉時間戳記），不要自己打。寫「這樣會發生什麼事」之前，先跑跑看。

## 檢查

需要 Docker（電腦上不用裝 ROS）。

```bash
verify/check_tutorial_ws.sh skeleton   # 編譯練習、每個 node 都能啟動
verify/check_tutorial_ws.sh solution   # 套上解答，編譯並執行每一章
verify/build_docs.sh                   # 檢查網站能不能產生（strict 模式）
verify/build_docs.sh serve             # 在 http://localhost:8000 預覽網站
```

新增一章時，把它加進 `verify/check_tutorial_ws.sh`；需要額外的 ROS 套件，就加到 `verify/check.Dockerfile`。

## 發布給學生

維護的人在 `dev` 準備好之後執行：

```bash
verify/release.sh            # 從 dev 產生 main（Exercises: ……）和 solution（Solutions: ……）
git push origin main solution
```
