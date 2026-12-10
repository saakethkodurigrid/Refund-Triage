"""PostToolUse hook: runs AFTER every Edit/Write. Formats the edited Python file with ruff.

It never blocks (always exits 0): formatting is housekeeping, not a gate.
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
if file_path.endswith(".py"):
    ruff = shutil.which("ruff")
    if ruff:
        subprocess.run([ruff, "format", "--quiet", file_path], check=False)
    elif shutil.which("uv"):
        subprocess.run(["uv", "run", "ruff", "format", "--quiet", file_path], check=False)

sys.exit(0)
