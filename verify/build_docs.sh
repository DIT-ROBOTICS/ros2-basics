#!/usr/bin/env bash
# Build the docs site into site/ (strict: a broken link or a missing snippet file fails the build).
#   verify/build_docs.sh          build once
#   verify/build_docs.sh serve    preview at http://localhost:8000 with live reload
set -euo pipefail
cd "$(dirname "$0")/.."

# Snippets that use line numbers ("file:start:end") must still point at the right lines.
check_line() {  # file line expected-start
  local got; got=$(sed -n "$2p" "$1")
  [[ "$got" == "$3"* ]] || { echo "build_docs: $1:$2 is '$got', expected '$3...'. Update the snippet line numbers in the docs." >&2; exit 1; }
}
check_line tutorial_ws_solution/src/ch01_basics/my_hello_cpp/CMakeLists.txt 24 "add_executable(hello"
check_line tutorial_ws_solution/src/ch01_basics/my_hello_cpp/CMakeLists.txt 26 "install(TARGETS hello"
check_line tutorial_ws_solution/src/ch01_basics/my_hello_py/setup.py 25 "    entry_points={"
check_line tutorial_ws_solution/src/ch01_basics/my_hello_py/setup.py 29 "    },"
CMD="mkdocs build"
PORTS=()
if [[ "${1:-}" == serve ]]; then CMD="mkdocs serve -a 0.0.0.0:8000"; PORTS=(-p 8000:8000); fi
docker run --rm "${PORTS[@]}" --user "$(id -u):$(id -g)" -e HOME=/tmp \
  -v "$PWD:/repo" -w /repo python:3.12-slim \
  sh -c "pip install -q --user --no-warn-script-location -r tutorial_ws/docs/requirements.txt && /tmp/.local/bin/$CMD"
