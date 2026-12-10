# Starter kit

Copy this folder's contents into the root of your own project and adapt. Everything here is
generic; fill in the `<…>` parts.

```bash
cp -r starter-kit/. /path/to/your-project/
cd /path/to/your-project
mv AGENTS.template.md AGENTS.md
mv CLAUDE.template.md CLAUDE.md
mv SPEC.template.md SPEC.md
mv CHECKLIST.template.md CHECKLIST.md
```

| File | What to do with it |
|---|---|
| `AGENTS.md` | Fill in your commands, conventions and gotchas. Keep it short: only what an agent can't find by reading the code |
| `CLAUDE.md` | Leave as `@AGENTS.md` plus Claude-only notes |
| `SPEC.md` | Fill it from the client brief, or let the `writing-client-specs` skill interview you |
| `CHECKLIST.md` | One row per acceptance criterion |
| `scripts/check_checklist.py` | Works as is if your rows start with `| AC-` |
| `.claude/settings.json` | Deny rules and the four hooks. Edit the test command in `.claude/hooks/stop_gate.py` if you don't use `uv run pytest` |
| `.claude/hooks/` | `protect_files.py`, `format_after_edit.py`, `stop_gate.py`. Read [../docs/HOOKS.md](../docs/HOOKS.md) first |
| `.claude/ALWAYS.md` | Four or five rules to re-inject after compaction |
| `.claude/skills/writing-client-specs/` | Works as is |
| `.claude/agents/spec-reviewer.md` | Works as is |

If you only do three things: a short AGENTS.md, a SPEC.md with numbered criteria, and the Stop hook.
