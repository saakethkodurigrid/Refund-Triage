"""Stop hook: runs every time Claude tries to end its turn. Exit 2 sends it back to work.

1. If nothing in the repo changed (git status is clean), let Claude stop: it was only
   answering a question, so there is nothing to check.
2. Run the test suite. Failures go back to Claude on stderr.
3. Run the checklist gate (scripts/check_checklist.py).

Claude Code ends the turn after a Stop hook blocks 8 times in a row with no tool call
in between, so a broken check can't trap a session forever.
"""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

try:
    json.load(sys.stdin)  # we don't need the payload, but read it so the pipe is drained
except json.JSONDecodeError:
    pass

project = Path(os.environ.get("CLAUDE_PROJECT_DIR") or ".").resolve()

status = subprocess.run(
    ["git", "status", "--porcelain"], cwd=project, capture_output=True, text=True
)
if status.returncode == 0 and not status.stdout.strip():
    sys.exit(0)

pytest_cmd = (
    ["uv", "run", "pytest", "-q", "-p", "no:warnings"]
    if shutil.which("uv")
    else [sys.executable, "-m", "pytest", "-q", "-p", "no:warnings"]
)
tests = subprocess.run(pytest_cmd, cwd=project, capture_output=True, text=True)
output = tests.stdout + tests.stderr
if tests.returncode != 0 and ("Failed to spawn" in output or "No module named pytest" in output):
    print(
        "Not done: pytest isn't installed here. Run `uv add --dev pytest`, then write a test.",
        file=sys.stderr,
    )
    sys.exit(2)
if tests.returncode == 5:  # pytest's code for "no tests were collected"
    print("Not done: no tests found yet. Write a test first.", file=sys.stderr)
    sys.exit(2)
if tests.returncode != 0:
    tail = "\n".join(output.strip().splitlines()[-25:])
    print("Not done: the test suite fails.\n" + tail, file=sys.stderr)
    sys.exit(2)

gate = subprocess.run(
    [sys.executable, str(project / "scripts" / "check_checklist.py")],
    cwd=project,
    capture_output=True,
    text=True,
)
if gate.returncode != 0:
    print(gate.stderr.strip(), file=sys.stderr)
    sys.exit(2)

sys.exit(0)
