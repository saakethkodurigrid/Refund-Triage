# Hooks: the part people skip

A hook is **your own script that Claude Code runs at a fixed moment**: before a tool runs, after
it runs, when Claude tries to finish, when a session starts, and so on. It runs every time,
whatever the model decides. That's the difference from CLAUDE.md:

| | Suggestion | Guarantee |
|---|---|---|
| Who decides | The model reads it and decides | Claude Code (the harness) runs it every time |
| Examples | Your prompt, CLAUDE.md, AGENTS.md, skills | Hooks, `permissions.deny`, CI, branch protection |
| Use for | Preferences, know-how | Must always happen, must never happen |

Rule of thumb: if you keep adding "IMPORTANT" to a CLAUDE.md line and it still gets missed, it
belongs in a hook. If a hook only enforces a preference, delete it and let the model judge.

---

## 1. Anatomy of a hook

Hooks are registered in a settings file under `"hooks"`:

```json
{
  "hooks": {
    "PreToolUse": [                      ← the moment (event)
      {
        "matcher": "Edit|Write",         ← which tools (a regex on the tool name)
        "hooks": [
          {
            "type": "command",
            "command": "python3 \"$CLAUDE_PROJECT_DIR\"/.claude/hooks/protect_files.py"
          }
        ]
      }
    ]
  }
}
```

**Where the settings file lives**

| File | Applies to | Commit it? |
|---|---|---|
| `.claude/settings.json` | Everyone on this project | Yes: this is how the team gets the guarantees |
| `.claude/settings.local.json` | Only you, this project | No (gitignored) |
| `~/.claude/settings.json` | Only you, every project | n/a |

**The moments you'll use most**

| Event | Runs | Typical use |
|---|---|---|
| `SessionStart` | When a session starts, resumes, is cleared, compacted or forked (matcher `startup`, `resume`, `clear`, `compact`, `fork`) | Add context; re-inject rules after compaction |
| `UserPromptSubmit` | When you send a prompt | Add context, block prompts with secrets |
| `PreToolUse` | Before a tool call | **Block** things: protected files, dangerous commands |
| `PostToolUse` | After a tool call succeeds | Format, lint, log |
| `Stop` | When Claude tries to end its turn | **Gate** "done": tests, checklist |
| `Notification` | When Claude needs you (permission, idle) | Desktop or chat notification |

**What your script receives:** JSON on stdin. For `PreToolUse` it looks like:

```json
{
  "session_id": "…",
  "cwd": "/path/to/refund-triage",
  "hook_event_name": "PreToolUse",
  "tool_name": "Edit",
  "tool_input": { "file_path": "/path/to/refund-triage/tests/test_triage.py", "old_string": "…", "new_string": "…" }
}
```

For a `Bash` tool call, `tool_input.command` holds the command.

**What your script returns: the exit code**

| Exit code | Meaning |
|---|---|
| `0` | Carry on. (For `SessionStart` and `UserPromptSubmit`, what you print to stdout is added to Claude's context.) |
| `2` | **Block.** What you print to **stderr** is sent to Claude as the reason, so it can adjust. On `Stop`, Claude keeps working. |
| anything else | A non-blocking error: shown to you, the action still goes ahead. |

The most common bug: exiting `1` and expecting a block. Only `2` blocks.

---

## 2. Build your first hook in six steps

Goal: Claude can never edit `.env`.

**Step 1. Write the script** at `.claude/hooks/protect_env.py`:

```python
import json, sys

payload = json.load(sys.stdin)
path = (payload.get("tool_input") or {}).get("file_path", "")
if path.endswith(".env"):
    print(f"Blocked: {path} holds secrets and is never edited by an agent.", file=sys.stderr)
    sys.exit(2)
sys.exit(0)
```

**Step 2. Test it by hand, before Claude ever runs it.** Feed it the JSON Claude Code would send:

```bash
echo '{"tool_name":"Edit","tool_input":{"file_path":"/repo/.env"}}' | python3 .claude/hooks/protect_env.py
echo "exit=$?"      # expect the "Blocked" message and exit=2

echo '{"tool_name":"Edit","tool_input":{"file_path":"/repo/app/main.py"}}' | python3 .claude/hooks/protect_env.py
echo "exit=$?"      # expect exit=0
```

These `/repo/…` paths suit `protect_env.py`, which only looks at the end of the file name. The
repo's own `protect_files.py` (§3) ignores files outside the project, so `/repo/.env` gives
exit 0 there. Test it with paths inside this repo instead:

```bash
echo '{"tool_name":"Edit","tool_input":{"file_path":".env"}}' | python3 .claude/hooks/protect_files.py
echo "exit=$?"      # expect "Blocked" and exit=2

touch .claude/LOCK_TESTS
echo '{"tool_name":"Edit","tool_input":{"file_path":"tests/test_triage.py"}}' | python3 .claude/hooks/protect_files.py
echo "exit=$?"      # expect "Blocked: tests are locked" and exit=2
rm .claude/LOCK_TESTS
```

**Step 3. Register it** in `.claude/settings.json` under `PreToolUse` with matcher `Edit|Write|MultiEdit`
(see the anatomy above). Use `"$CLAUDE_PROJECT_DIR"` so the path works from any folder.

**Step 4. Load it.** Run `/hooks` to see it listed. Claude Code watches the settings files and
normally picks up the change on its own; if the hook isn't listed, start a new session.

**Step 5. Try to break it.** Ask Claude: "Add a comment to .env". You should see the edit blocked
and Claude read your reason.

**Step 6. Commit** `.claude/settings.json` and `.claude/hooks/` so the whole team gets it. Do
this in your own project. In this training repo you're on a tag, not a branch, so a commit
there is left behind at the next `git checkout`. Either skip the commit, or run
`git switch -c my-hooks` first.

---

## 3. The four hooks in this repo

Three are Python scripts in `.claude/hooks/`. The fourth is a one-line `cat` command written
straight into `.claude/settings.json`.

### PreToolUse · `protect_files.py`: block before it happens
- Always blocks edits to `.env` and `.env.*` files (such as `.env.local`), in any folder. `.env.example` is
  allowed: it lists the setting names, not the secrets.
- Blocks edits under `tests/` while `.claude/LOCK_TESTS` exists.

The workflow this enables: write and review the tests in one chat, then `touch .claude/LOCK_TESTS`
and build against them in the next chat. The agent can't make tests pass by changing them.
`rm .claude/LOCK_TESTS` to unlock.

### PostToolUse · `format_after_edit.py`: housekeeping after every edit
Runs `ruff format` on any edited `.py` file. It never exits 2: formatting is never a reason to
block. If the file can't be formatted it exits 1, so you see "Not formatted" and the reason
while the edit still goes ahead. Usual reasons: ruff isn't installed in the project (fix:
`uv add --dev ruff`), or the file has a syntax error.

### Stop · `stop_gate.py`: no "done" without proof
When Claude tries to finish:
1. If `git status` is clean, it lets Claude stop (it was only answering a question).
2. Runs `uv run pytest -q`. A failure → exit 2 with the last lines of output on stderr.
3. Runs `scripts/check_checklist.py`. An open row → exit 2 with the open rows.

What you'll see:

```
● All done! Refund triage is complete.
  ⎿  Stop hook: Checklist not done. Open rows: AC-6
● One row is still open. Running the timeout check for AC-6…
```

Claude Code ends the turn after a Stop hook blocks 8 times in a row with no tool call in
between (the count resets when Claude calls a tool; `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP` changes
the limit), so a broken check can't trap a session. If you want only one push-back per turn, read
`stop_hook_active` from the input JSON and exit 0 when it's `true`.

### SessionStart (matcher `compact`) · `cat .claude/ALWAYS.md`: survive compaction
When a long session is compacted, rules you only said in chat can be lost. Whatever this hook prints
is added back into context right after compaction. Keep `ALWAYS.md` to four or five lines.

---

## 4. More recipes

**Block dangerous shell commands** (PreToolUse, matcher `Bash`):

```python
import json, re, sys
cmd = (json.load(sys.stdin).get("tool_input") or {}).get("command", "")
# rm -rf on /, ~ or . deletes everything there; DROP TABLE is SQL that deletes a database table.
if re.search(r"\brm\s+-rf\s+(/|~|\.)(\s|$)", cmd) or "DROP TABLE" in cmd.upper():
    print(f"Blocked dangerous command: {cmd}", file=sys.stderr)
    sys.exit(2)
```

**Get notified when Claude needs you** (Notification, no matcher). On macOS (`osascript` is
the Mac's built-in scripting tool):

```json
"Notification": [{ "hooks": [{ "type": "command",
  "command": "osascript -e 'display notification \"Claude Code needs you\" with title \"Claude Code\"'" }] }]
```
On Linux use `notify-send 'Claude Code' 'Claude Code needs you'`.

**Log every command Claude runs** (PostToolUse, matcher `Bash`): append
`tool_input.command` with a timestamp to `.claude/command-log.txt`. Useful for your AI-usage log.

**Run only the relevant tests after an edit** (PostToolUse): map `app/x.py` → `tests/test_x.py` and
run it; print failures on stderr with exit 2 so Claude sees them immediately.

**Judgement calls:** besides `"type": "command"`, hooks can ask a model to decide
(`"type": "prompt"`). Start with plain scripts; reach for these only when a rule really needs judgement.

---

## 5. Debugging checklist

| Symptom | Likely cause |
|---|---|
| Hook never runs | Settings JSON invalid (`python3 -m json.tool .claude/settings.json`), wrong event name, matcher doesn't match the tool name, or session not restarted |
| "command not found" | Use `"$CLAUDE_PROJECT_DIR"/…` or absolute paths; on Windows `python` instead of `python3` |
| Blocks nothing | Exiting 1 instead of 2, or printing the reason to stdout instead of stderr |
| Claude doesn't understand why it's blocked | Your stderr message is vague. Say what was blocked, why, and what to do instead |
| Stop hook loops | Your check can never pass (e.g. a broken test you locked). Fix the check, or use `stop_hook_active` |
| Slow sessions | A PostToolUse hook runs the whole test suite after every edit. Run one file, or move it to Stop |

Always test a hook by piping JSON into it (step 2 above) before blaming Claude Code.

---

## 6. Limits and safety

- A hook on `Edit` doesn't stop Claude changing a file through a shell command. Add matching
  `permissions.deny` rules (this repo denies `Read(./.env)` and `Edit(./.env)`), and use the
  sandbox (`/sandbox`) for stronger isolation.
- Bash deny rules match the command text from the start, with `*` as a wildcard. So
  `Bash(git push --force *)` alone misses `git push origin main --force` and
  `--force-with-lease`; this repo also denies `Bash(git push * --force*)` and friends. They
  still can't catch every spelling (`git push origin +main` force-pushes too), so the real
  guarantee is branch protection on the server.
- Hooks run on your machine with your permissions. **Read the hooks in any repo you clone before
  you trust the folder**: a hook is code that runs automatically.
- Hooks are a Claude Code feature. With Codex or OpenCode, get the same guarantee from git and CI:

```bash
# .git/hooks/pre-commit  (chmod +x): works with any agent, and with humans
#!/bin/sh
uv run pytest -q && uv run python scripts/check_checklist.py
```

and the same two commands as a required CI job on every pull request. This repo's is
[.github/workflows/ci.yml](../.github/workflows/ci.yml); in your own project, make it a required check in the
branch protection rules so a red run blocks the merge. (This training repo skips that: learners
only clone it, they never push to it.)
