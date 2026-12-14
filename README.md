# DIT Robotics ROS 2 基礎教學

教學網站（中文 / English）：**https://dit-robotics.github.io/ros2-basics/**

這個 repo 是教學的練習 workspace：每一章的 package 都已經建好，你照著網站的教學，把 `TODO` 寫完。

## 開始

照網站第 1 章的「開啟環境」做：

```bash
git clone https://github.com/DIT-ROBOTICS/ros2-basics.git
cd ros2-basics/docker
docker compose up -d --build
docker compose exec ros2 bash
```

## 分支

| 分支 | 內容 |
|---|---|
| `main` | 練習：程式裡有 `TODO` 等你寫 |
| `solution` | 解答：同樣的檔案，`TODO` 都寫好了 |

先自己寫，卡住再看解答。只看某一章要寫的部分：

```bash
git fetch origin solution
git diff main origin/solution -- tutorial_ws/src/ch02_topic
```

## 資料夾

| 資料夾 | 是什麼 |
|---|---|
| `tutorial_ws/` | 練習的 ROS 2 workspace，每章一個資料夾：`src/ch01_basics/`、`src/ch02_topic/`…… |
| `docker/` | ROS 2 的環境（Docker 課用的 Dockerfile 和 docker-compose） |
| `homework_demo/` | Terminal 指令練習：`./hw` |

---

**English:** the tutorial is at https://dit-robotics.github.io/ros2-basics/ (switch the language at the top). `main` has the
exercises with `TODO`s; the `solution` branch has them filled in. Start with chapter 1, "Open the
environment".
