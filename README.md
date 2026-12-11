# refund-triage · AI SDLC companion repo

This repo goes with the FDE session **"From prompting to engineering: AI SDLC with coding agents."**
It's a small, working FastAPI service (Northwind Apparel's refund triage API) built the way the
session teaches: spec first, notes for the agent, a plan, tests and a checklist, guarantees
(hooks and deny rules), a fresh-context review, skills, and safe habits.

Every step is a **git tag**, so you can check out any step and see exactly what changed.

> The code is deliberately small. The point is the files around the code: SPEC.md, CLAUDE.md,
> AGENTS.md, PLAN.md, CHECKLIST.md, `.claude/settings.json`, the hooks and the skills.

## Before you start

- A coding agent: Claude Code (recommended for the hooks part), Codex or OpenCode.
- Python 3.11+ and [uv](https://docs.astral.sh/uv/). No uv? `pip install fastapi httpx pydantic pytest mypy ruff` works too; replace `uv run` with nothing in the commands below.
- Git.

```bash
git clone https://github.com/saakethkodurigrid/Refund-Triage.git refund-triage && cd refund-triage
uv sync
uv run pytest -q          # 20 passed
claude                    # or: codex / opencode
```

## The steps

```bash
git tag                          # list the steps
git checkout step-4-checks       # jump to a step
git diff step-3-plan step-4-checks --stat   # see what a step added
git checkout main                # back to the finished version
```

| Tag | Step | What it adds | Read |
|---|---|---|---|
| `step-0-just-prompt` | Just prompt | The one-prompt version: looks done, fails the client's checks | [walkthrough §0](docs/WALKTHROUGH.md#step-0-just-prompt) |
| `step-1-spec` | 1 · Spec | `docs/client-email.md`, `SPEC.md` | [§1](docs/WALKTHROUGH.md#step-1-the-spec) |
| `step-2-notes` | 2 · Notes | `AGENTS.md`, `CLAUDE.md`, folder notes, a path rule | [§2](docs/WALKTHROUGH.md#step-2-notes-for-the-agent) |
| `step-3-plan` | 3 · Plan | `PLAN.md`, `docs/contract.md` | [§3](docs/WALKTHROUGH.md#step-3-plan-first) |
| `step-4-checks` | 4 · Checks | Real code, tests per criterion, `CHECKLIST.md`, `scripts/check_checklist.py` | [§4](docs/WALKTHROUGH.md#step-4-checks) |
| `step-5-guarantees` | 5 · Guarantees | `.claude/settings.json`, four hooks | [§5](docs/WALKTHROUGH.md#step-5-guarantees) and **[HOOKS.md](docs/HOOKS.md)** |
| `step-6-review` | 6 · Review | `spec-reviewer` subagent, `REVIEW.md`, two fixes | [§6](docs/WALKTHROUGH.md#step-6-fresh-review) |
| `step-7-skills` | 7 · Skills | Three skills in `.claude/skills/` | [§7](docs/WALKTHROUGH.md#step-7-skills) and **[SKILLS.md](docs/SKILLS.md)** |
| `step-8-safe` | 8 · Tidy & safe | `PROGRESS.md`, security rules | [§8](docs/WALKTHROUGH.md#step-8-tidy-and-safe) |

## Three ways to use this repo

1. **Read it (20 min).** Walk the tags in order with `git diff`. Read the walkthrough section for each.
2. **Replay it (60–90 min).** Start from `step-0-just-prompt` on a new branch and redo each step
   yourself with your agent, using the prompts in the walkthrough. Compare your files with the tag.
3. **Do the exercise (30 min).** A new client brief in [docs/EXERCISE.md](docs/EXERCISE.md): spec,
   checklist and one tested slice, on your own.

## Map of the repo

```
SPEC.md              what the client wants, as testable criteria
PLAN.md              the approved build plan
CHECKLIST.md         one row per criterion, with evidence
PROGRESS.md          hand-over notes between chats
REVIEW.md            what the fresh-context review found
AGENTS.md            notes for every agent (Codex, OpenCode, Cursor, Claude Code…)
CLAUDE.md            @AGENTS.md + Claude-only notes
app/                 the service (app/api/CLAUDE.md: notes for the API folder)
tests/               one test per criterion (tests/CLAUDE.md: notes for tests)
scripts/             check_checklist.py: the checklist gate
legacy/              old code that's still live. Don't copy it.
.claude/settings.json   deny rules + hook registrations   ← the guarantees
.claude/hooks/          the hook scripts
.claude/rules/          a rule that loads only for app/models.py
.claude/agents/         the spec-reviewer subagent
.claude/skills/         writing-client-specs, running-checks, release
.github/workflows/ci.yml   the same checks on every push and PR, whichever agent wrote the code
starter-kit/         templates to copy into your own project
docs/                walkthrough, hooks guide, skills guide, exercise
```

## Copy this into your own project

See [starter-kit/README.md](starter-kit/README.md). Start with three things: a short `AGENTS.md`,
a `SPEC.md` with numbered criteria, and the Stop hook. Those three remove most "it said done but
it wasn't" moments.

## Using Codex or OpenCode

- Both read `AGENTS.md`. OpenCode also reads `.claude/skills/`; Codex reads skills from `.agents/skills/`
  (copy or symlink the folders).
- Hooks and `.claude/settings.json` are Claude Code features. With another agent, get the same
  guarantee from a git pre-commit hook or a CI job that runs `uv run pytest -q` and
  `uv run python scripts/check_checklist.py`. This repo's CI job is
  [.github/workflows/ci.yml](.github/workflows/ci.yml). See the last section of [HOOKS.md](docs/HOOKS.md).
