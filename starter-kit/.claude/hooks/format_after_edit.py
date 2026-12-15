"""PostToolUse hook: runs AFTER every Edit/Write. Formats the edited Python file with ruff.

It never blocks: formatting is housekeeping, not a gate. It exits 0, or 1 (a non-blocking
error you can see) when neither ruff nor uv is installed.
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
    else:
        # Exit 1 is a non-blocking error: the edit stands, but you see this message.
        # (With exit 0 it would be hidden.)
        print(f"Not formatted: neither ruff nor uv is installed ({file_path}).", file=sys.stderr)
        sys.exit(1)

sys.exit(0)
