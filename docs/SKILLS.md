# Skills: write a procedure once, load it only when needed

A skill is a folder with a `SKILL.md` file, plus any reference files and scripts the procedure needs.

```
.claude/skills/writing-client-specs/
├── SKILL.md                      required: name, description, steps
├── references/
│   ├── question-bank.md          read only when a step needs it
│   └── ears-patterns.md          read only when a step needs it
└── scripts/
    └── check_spec.py             run, not read
```

## Why skills, not a longer CLAUDE.md

CLAUDE.md loads in full into **every** session. A 400-line CLAUDE.md with a release procedure,
a review checklist and a runbook makes every bug fix carry hundreds of lines it never uses, and
the important lines get lost.

Skills load in three stages (**progressive disclosure**):

1. **Always:** only each skill's `name` and `description`, one line per skill.
2. **When the task matches the description:** the SKILL.md body.
3. **Only if a step needs it:** files in `references/`; scripts in `scripts/` are run, and only
   their output enters context.

So you can install dozens of skills, and each one takes up context only when it's used.

## Create a skill in five steps

**1. Start from a real failure.** Run the task without a skill and note where the agent goes
wrong (it forgets assumptions, writes untestable criteria…). Those notes are what the skill must fix.

**2. Make the folder and SKILL.md.**

```bash
mkdir -p .claude/skills/writing-client-specs
```

```markdown
---
name: writing-client-specs
description: Turns a client brief, email or call notes into SPEC.md with testable acceptance
  criteria. Use when the user shares a brief or asks for a spec, requirements or acceptance criteria.
---
1. Read the brief. List every gap…
2. Interview the user one question at a time…
…
5. Run `python3 ${CLAUDE_SKILL_DIR}/scripts/check_spec.py SPEC.md`. Fix what it reports and run it
   again. Finish only when it passes.
```

**3. Write the description carefully.** The agent chooses skills from this line alone.
- Say **what** it does and **when** to use it, with words a user would actually type.
- Good: "Turns a client brief… Use when the user shares a brief or asks for a spec…"
- Bad: "Helps with documents." It never matches anything.

**4. Keep the body short.** Steps, not essays: the agent already knows what a spec is. Under about
500 lines; move detail into `references/` (one level deep, so nothing is missed) and fixed,
fragile operations into `scripts/`.

**5. Test it.** Start a new session, run `/skills` to see it listed, then ask for the task in
plain words ("here's a brief, write the spec"). Check the skill loaded and the result passes its
check. If it didn't trigger, improve the description, not the body.

## Useful frontmatter (Claude Code)

| Field | Effect |
|---|---|
| `disable-model-invocation: true` | Claude never starts it on its own; you start it by typing `/name`. Use for anything with side effects: release, deploy, sending messages. It isn't a lock: if you *ask* Claude to do the task, it can still read SKILL.md and follow it by hand. The real guard for side effects is deny rules and approval prompts |
| `user-invocable: false` | Hidden from the `/` menu; only Claude uses it |
| `allowed-tools` | Tools the skill may use without asking, e.g. `Bash(uv run pytest *)` |
| `context: fork` | Runs the skill in a subagent with its own context |
| `paths` | Only activates for matching files |

## Degrees of freedom

- **High** (open field): judgement steps, several valid approaches. `writing-client-specs`.
- **Low** (narrow bridge): fragile steps, exact commands, a fixed order, stop-and-ask on anything
  unexpected. `release`.

## Where skills live

| Location | Scope |
|---|---|
| `.claude/skills/` | This project; commit it so the team gets it |
| `~/.claude/skills/` | You, every project |
| A plugin | Shared across teams |

Skills follow the open Agent Skills format, so the same folder mostly works in other agents.
OpenCode reads `.claude/skills/` too. Codex reads `.agents/skills/`; link it with
`mkdir -p .agents && ln -s ../.claude/skills .agents/skills` (`git status` then shows
`?? .agents/`; that's expected). Two things are Claude Code only:
`disable-model-invocation` (Codex will use a manual-only skill on its own) and
`${CLAUDE_SKILL_DIR}` (empty elsewhere, so script commands need the real path).

## Skill or something else?

| Mechanism | Loads | Use for |
|---|---|---|
| CLAUDE.md / AGENTS.md | Every session, in full | Facts that always apply |
| Folder notes, `.claude/rules/` | When working in that area | Rules for one part of the code |
| Skill | Description always; body when used | Procedures, checklists, long reference |
| Hook, deny rule | Every time, enforced | Must always / must never |
| Subagent | When delegated, own context | Big searches, fresh review |

Pasted the same instructions twice? Make a skill. A CLAUDE.md section turning into steps? Make a skill.
