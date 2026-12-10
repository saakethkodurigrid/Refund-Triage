"""Fail (exit 2) while any CHECKLIST.md row is not Done with evidence.

Used by the Stop hook (.claude/hooks/stop_gate.py) and the release skill.
Exit code 2 is what tells Claude Code to block the stop; stderr becomes the reason.
"""

import sys
from pathlib import Path

checklist = Path(__file__).resolve().parent.parent / "CHECKLIST.md"

open_rows = []
for line in checklist.read_text().splitlines():
    if not line.startswith("| AC-"):
        continue
    cells = [c.strip() for c in line.strip("|").split("|")]
    row_id, status, evidence = cells[0], cells[2], cells[3]
    if status != "Done" or evidence in ("", "—", "-"):
        open_rows.append(row_id)

if open_rows:
    print("Checklist not done. Open rows: " + ", ".join(open_rows), file=sys.stderr)
    print("Run the check for each row, paste the command and result into Evidence,", file=sys.stderr)
    print("then mark it Done.", file=sys.stderr)
    sys.exit(2)

print("Checklist complete")
