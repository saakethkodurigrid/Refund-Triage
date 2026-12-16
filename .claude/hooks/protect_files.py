"""PreToolUse hook: runs BEFORE every Edit/Write. Exit 2 blocks the edit.

- Always blocks edits to .env and .env.* files, except .env.example (it holds no secrets,
  only the names of the settings, and is meant to be edited).
- Blocks edits under tests/ while the file .claude/LOCK_TESTS exists. Workflow: write and
  review the tests in one chat, then `touch .claude/LOCK_TESTS` and build against them in
  the next chat. `rm .claude/LOCK_TESTS` to unlock.

Claude Code sends the tool call as JSON on stdin, e.g.
{"tool_name": "Edit", "tool_input": {"file_path": "/repo/tests/test_x.py", ...}, ...}
Whatever this script prints to stderr is shown to Claude as the reason.
"""

import json
import os
import sys
from pathlib import Path

try:
    payload = json.load(sys.stdin)
except json.JSONDecodeError:
    print("Blocked: could not read the hook input", file=sys.stderr)
    sys.exit(2)

file_path = (payload.get("tool_input") or {}).get("file_path", "")
if not file_path:
    sys.exit(0)

project = Path(os.environ.get("CLAUDE_PROJECT_DIR") or payload.get("cwd") or ".").resolve()
target = Path(file_path)
if not target.is_absolute():
    target = project / target
try:
    rel = target.resolve().relative_to(project).as_posix()
except ValueError:
    sys.exit(0)  # outside the project: not this hook's business

name = rel.rsplit("/", 1)[-1]  # the file name, in any folder
if name == ".env" or (name.startswith(".env.") and name != ".env.example"):
    print(f"Blocked: {rel} holds secrets and is never edited by an agent.", file=sys.stderr)
    sys.exit(2)

if rel.startswith("tests/") and (project / ".claude" / "LOCK_TESTS").exists():
    print(
        f"Blocked: tests are locked (.claude/LOCK_TESTS exists), so {rel} can't change. "
        "Make the code pass the tests instead. If a test is genuinely wrong, stop and "
        "tell the user which test and why.",
        file=sys.stderr,
    )
    sys.exit(2)

sys.exit(0)
