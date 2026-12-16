"""PostToolUse hook: runs AFTER every Edit/Write. Formats the edited Python file with ruff.

It never blocks: formatting is housekeeping, not a gate. It exits 0 when the file was
formatted, or 1 (a non-blocking error you can see) when it couldn't be, e.g. ruff isn't
installed or the file has a syntax error. The message gives the reason.
"""

import json
import shutil
import subprocess
import sys

try:
    payload = json.load(sys.stdin)
except json.JSONDecodeError:
    sys.exit(0)

file_path = (payload.get("tool_input") or {}).get("file_path", "")
if not file_path.endswith(".py"):
    sys.exit(0)

ruff = shutil.which("ruff")
if ruff:
    cmd = [ruff, "format", file_path]
elif shutil.which("uv"):
    cmd = ["uv", "run", "ruff", "format", file_path]
else:
    cmd = []

# Exit 1 is a non-blocking error: the edit stands, but you see the message.
# (With exit 0 it would be hidden.)
if not cmd:
    print(f"Not formatted: neither ruff nor uv is installed ({file_path}).", file=sys.stderr)
    sys.exit(1)

result = subprocess.run(cmd, capture_output=True, text=True, check=False)
if result.returncode != 0:
    output = (result.stderr + result.stdout).strip()
    if "Failed to spawn" in output:
        reason = "ruff isn't installed in this project (uv add --dev ruff)"
    else:
        lines = [line for line in output.splitlines() if line.strip()]
        reason = lines[0] if lines else f"ruff exited {result.returncode}"
    print(f"Not formatted ({file_path}): {reason}", file=sys.stderr)
    sys.exit(1)

sys.exit(0)
