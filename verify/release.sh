#!/bin/bash
# Builds the students' branches from dev (never edit them by hand):
#   main      the exercises: tutorial_ws/src (with TODOs), docker/, homework_demo/, a student README
#   solution  main with tutorial_ws_solution/src copied over tutorial_ws/src
# Each run adds one commit to each branch ("Exercises: ..." / "Solutions: ..."); solution also records main
# as a parent, so `git diff main solution` shows only the answers and nobody needs a force-pull.
# Usage: verify/release.sh [label]      (label defaults to today's date). Then push main and solution.
set -euo pipefail
cd "$(dirname "$0")/.."
src=dev
label="${1:-$(date +%F)}"
gitdir="$(git rev-parse --absolute-git-dir)"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT

tree_of() {  # write directory $1 as a git tree, print its id
  (cd "$1" && GIT_DIR="$gitdir" GIT_WORK_TREE="$1" GIT_INDEX_FILE="$tmp/index" git add -A . \
    && GIT_DIR="$gitdir" GIT_INDEX_FILE="$tmp/index" git write-tree)
  rm -f "$tmp/index"
}
commit() {  # branch, tree, message, extra parents...
  local branch=$1 tree=$2 msg=$3; shift 3
  local head; head="$(git rev-parse -q --verify "refs/heads/$branch" || true)"
  if [ -n "$head" ] && [ "$(git rev-parse "$head^{tree}")" = "$tree" ]; then
    echo "$branch: no changes"; return
  fi
  local args=(); [ -n "$head" ] && args+=(-p "$head"); for p in "$@"; do args+=(-p "$p"); done
  local c; c="$(git commit-tree "$tree" "${args[@]}" -m "$msg")"
  git update-ref "refs/heads/$branch" "$c"
  echo "$branch: $(git log --oneline -1 "$c")"
}

# main
mkdir "$tmp/main"
git archive "$src" docker homework_demo tutorial_ws/README.md tutorial_ws/src release | tar -x -C "$tmp/main"
mv "$tmp/main/release/README.md" "$tmp/main/README.md"
mv "$tmp/main/release/gitignore" "$tmp/main/.gitignore"
rm -r "$tmp/main/release"
commit main "$(tree_of "$tmp/main")" "Exercises: $label"

# solution = main + the filled-in files
cp -a "$tmp/main" "$tmp/solution"
mkdir "$tmp/sol"
git archive "$src" tutorial_ws_solution/src | tar -x -C "$tmp/sol"
cp -a "$tmp/sol/tutorial_ws_solution/src/." "$tmp/solution/tutorial_ws/src/"
commit solution "$(tree_of "$tmp/solution")" "Solutions: $label" "$(git rev-parse main)"
