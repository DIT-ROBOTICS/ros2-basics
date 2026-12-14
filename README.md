# ROS 2 basics: development branch

This is `dev`, where the DIT Robotics basic ROS 2 tutorial is written. Students use the other branches:

| Branch | What it is |
|---|---|
| `main` | The students' exercises: `tutorial_ws/src` with `TODO`s, `docker/`, `homework_demo/`. Built from `dev` by `verify/release.sh`; never edit it by hand |
| `solution` | `main` with the `TODO`s filled in, also built by `verify/release.sh` |
| `dev` | Everything: code, solutions, the docs pages, checks, plans. Only the maintainer pushes here: make your own branch from `dev` (`surname/chapter`, e.g. `lin/ch04_interface`) and **open a pull request against `dev`.** |

The docs site (https://dit-robotics.github.io/ros2-basics/) is built from `dev` by
`.github/workflows/docs.yml`.

| Path | What it is |
|---|---|
| `tutorial_ws/src/` | One ready-made package per chapter; node files with `TODO`s that still compile |
| `tutorial_ws_solution/src/` | The same paths with the `TODO`s filled in, plus ch01's `my_hello_*` packages |
| `tutorial_ws/docs/`, `mkdocs.yml` | The docs site, English + 繁體中文 (MkDocs Material). Code blocks are pulled from the real files with `--8<--` |
| `docker/` | The students' ROS 2 container (from the Docker lecture) |
| `homework_demo/` | Terminal exercises (`./hw`) |
| `release/` | The student README and `.gitignore` that `verify/release.sh` puts on `main` |
| `verify/` | Checks: `check_tutorial_ws.sh` (build and run every chapter in Docker), `build_docs.sh` (strict docs build; `serve` to preview at http://localhost:8000), `release.sh` |
| `PLAN.md` | This year's course plan |
| `sections/`, `code/`, `build.py`, `template.html`, `unused/` | Last year's extra sections A–J, being folded into the chapters |

How to contribute (chapter structure, style, checks): see `CONTRIBUTING.md`.
