# Starter kit

Copy this folder's contents into the root of your own project, then fill in the `<…>` parts.
Everything here is generic: nothing in it is about refunds.

## Copy it in (safely)

Run this from your project's folder. It never overwrites a file you already have, and it
leaves this README behind. The example assumes your project sits next to `refund-triage`
(both in the same parent folder). If it doesn't, use the full path to `refund-triage/starter-kit/`
instead, **in double quotes** in case a folder name has a space (`pwd` inside `refund-triage`
prints its path).

Check first that your terminal is inside your project, not inside `refund-triage`: `pwd`
should end with your project's folder name.

```bash
rsync -a --ignore-existing --exclude README.md "../refund-triage/starter-kit/" ./

mv -n AGENTS.template.md AGENTS.md
mv -n CLAUDE.template.md CLAUDE.md
mv -n SPEC.template.md SPEC.md
mv -n CHECKLIST.template.md CHECKLIST.md
mv -n PROGRESS.template.md PROGRESS.md
ls | grep template     # prints nothing = all good; a name here = you already had that file
```

- **A `*.template.md` file is still there?** You already had `AGENTS.md`, `CLAUDE.md` or
  similar, and `mv -n` left yours alone. Copy across the parts you want by hand, then delete
  the template.
- **You already had `.claude/settings.json`?** `rsync` skipped it. Open
  `../refund-triage/starter-kit/.claude/settings.json` and merge its `"permissions"` and
  `"hooks"` blocks into yours by hand.
- **You already had a `.gitignore`?** `rsync` skipped that too. Add the lines from
  `../refund-triage/starter-kit/.gitignore` to yours, so `.env` is never committed.
- **On Windows** without `rsync`: use Git Bash or WSL, or copy the files in Explorer and skip
  any that already exist.

## What each file is for

| File | What to do with it |
|---|---|
| `AGENTS.md` | Fill in your commands, conventions and gotchas. Keep it short: only what an agent can't find by reading the code |
| `CLAUDE.md` | Leave as `@AGENTS.md` plus Claude-only notes |
| `SPEC.md` | Fill it from the client brief, or let the `writing-client-specs` skill interview you |
| `CHECKLIST.md` | One row per acceptance criterion |
| `PROGRESS.md` | One line per finished chat: what was done, what was decided, what's next |
| `.gitignore` | Keeps `.env` secrets and the test lock out of git. Add your own build folders |
| `scripts/check_checklist.py` | Works as is if your rows start with `| AC-` |
| `.claude/settings.json` | Deny rules and the four hooks: three scripts plus one `cat` command (see below before you start) |
| `.claude/hooks/` | `protect_files.py`, `format_after_edit.py`, `stop_gate.py`. Read [../docs/HOOKS.md](../docs/HOOKS.md) first |
| `.claude/ALWAYS.md` | Four or five rules to re-inject after compaction. Replace the `<…>` lines with yours |
| `.claude/skills/writing-client-specs/` | Works as is |
| `.claude/agents/spec-reviewer.md` | Works as is |

## Before your first chat: the Stop hook

The Stop hook (`stop_gate.py`) is on as soon as `.claude/settings.json` is in place. Whenever
something in the folder has changed, it won't let Claude finish until the tests pass and every
CHECKLIST.md row is Done. That's the point, but on day one there are no tests and every row is
open, so it would send Claude back every time it stops, even to ask you a question.

- **Turn it on once you have tests.** Until then, cut the `"Stop"` block out of
  `.claude/settings.json`: everything from `"Stop": [` down to the `],` that closes it, **comma
  included**. Keep it somewhere and paste it back later, comma and all, just before
  `"SessionStart"`. Each time, check the file with `python3 -m json.tool .claude/settings.json`:
  if it prints an error, no hooks load.
- **Not Python with uv?** In `stop_gate.py`, replace the whole `pytest_cmd = ( … )` block
  (five lines) with your test command, e.g. `pytest_cmd = ["npm", "test"]`.
  `format_after_edit.py` only touches `.py` files, so it does nothing in other languages.
- **The gate skips its checks when `git status` is clean**, because it assumes Claude was only
  answering a question. To see it work, leave a change uncommitted.

If you only do three things: a short AGENTS.md, a SPEC.md with numbered criteria, and the Stop hook.
