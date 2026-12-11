---
name: running-checks
description: Runs every check in this repo (tests per criterion, typecheck, lint, checklist) and reports results as evidence. Use when the user asks whether the work is done, asks for evidence, or before updating CHECKLIST.md.
---
1. Run each command and keep its last line of output:
   - `uv run pytest -q`
   - for each AC in CHECKLIST.md: `uv run pytest -q -k ac<n>`
   - `uv run mypy app`
   - `uv run ruff check app tests`
   - `uv run python scripts/check_checklist.py`
2. Report a table: check, command, result. Quote the real output; never summarise a
   failure as a pass.
3. If asked, update the Evidence column of CHECKLIST.md with
   `<command> · <result>` for rows whose check passed. Never mark a row Done without it.
