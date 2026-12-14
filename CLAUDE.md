# Agent context

The DIT Robotics basic ROS 2 tutorial. **Read `CONTRIBUTING.md` first**: branches, how a chapter is
built, writing style and checks all live there, and apply to agents too. `PLAN.md` has this year's
course plan. A maintainer may keep personal notes in `CLAUDE.local.md` (git-ignored).

## Rules for agents

- **Branches.** Only the maintainer commits to `dev`. Anyone else works on a branch made from `dev`,
  named `surname/chapter` (see `CONTRIBUTING.md`), and opens a pull request to `dev`. Never commit
  to `main` or `solution` by hand: `verify/release.sh` builds them.
- **Evidence.** Don't assume ROS is installed on the host: run everything in Docker. Every output
  on a page comes from a real run (timestamps may be removed); never type one by hand. Before
  stating how something behaves (an error message, what happens without `spin`), test it.
  - Run containers with `--user "$(id -u):$(id -g)" -e HOME=/tmp` so no files end up owned by root.
  - Add `-e USER=student` when the run uses `ros2 pkg create`.
- **Both languages.** Every page change updates the `.md` and the `.zh-TW.md` file.
- **Less, not more.** Readers are new members; cut detail a first-timer doesn't need.
- **Students are not expected to use an AI agent**: don't write pages that assume one.
- **Commits** only when asked. Never add a `Co-Authored-By: Claude` line or any other Claude
  attribution, in commits or PR descriptions.
- **Public repo.** Every branch is public: no private material from other repos or folders.
