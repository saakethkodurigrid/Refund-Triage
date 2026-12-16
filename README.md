# refund-triage · AI SDLC companion repo

This repo goes with the FDE session **"From prompting to engineering: AI SDLC with coding agents."**
It's a small, working FastAPI service (Northwind Apparel's refund triage API) built the way the
session teaches: spec first, notes for the agent, a plan, tests and a checklist, guarantees
(hooks and deny rules), a fresh-context review, skills, and safe habits.

Every step is a **git tag**, so you can check out any step and see exactly what changed.

> The code is deliberately small. The point is the files around the code: SPEC.md, CLAUDE.md,
> AGENTS.md, PLAN.md, CHECKLIST.md, `.claude/settings.json`, the hooks and the skills.

## Start here

New to coding agents? Do these in order. You don't need to know FastAPI: the code is small,
and the lessons are in the files around it.

**1. Install four tools**, then check each one answers in a terminal:

| Tool | Install | Check |
|---|---|---|
| Git | [git-scm.com/downloads](https://git-scm.com/downloads) | `git --version` |
| Python 3.11 or newer | [python.org](https://www.python.org/downloads/) or your package manager | `python3 --version` |
| uv (runs Python projects) | [docs.astral.sh/uv](https://docs.astral.sh/uv/getting-started/installation/) | `uv --version` |
| Claude Code | [code.claude.com/docs/en/setup](https://code.claude.com/docs/en/setup) | `claude --version` |

Codex or OpenCode work for most steps too. The hooks part (step 5) is Claude Code only.

This repo is for learning, not for contributing: you clone it and work locally, and you never
push to it. Your own project starts from the [starter kit](starter-kit/README.md).

**2. Get the repo and check it works:**

```bash
git clone https://github.com/saakethkodurigrid/Refund-Triage.git refund-triage && cd refund-triage
uv sync                   # installs everything into .venv/ in this folder
uv run pytest -q          # should end with: 20 passed
claude                    # start Claude Code here (or: codex / opencode)
```

The first time, Claude Code asks whether you trust this folder. The highlighted choice is
"No, exit", so pressing Enter straight away quits. Press ↓ to pick "Yes, I trust this folder",
then Enter. Saying yes lets the repo's hooks run: small Python scripts in `.claude/hooks/` that
Claude Code starts on its own (step 5 and [HOOKS.md](docs/HOOKS.md) explain them). In any repo
you clone, read the hooks before you say yes.

**While Claude Code is running**, the terminal belongs to it. To run git commands, either type
`/exit` to leave Claude Code (run `claude` again afterwards), or open a second terminal window
in the same folder. A **new chat** means `/clear` inside Claude Code, or `/exit` and `claude`.

**3. Learn the words (5 min):** [docs/GLOSSARY.md](docs/GLOSSARY.md) explains spec, acceptance
criterion, hook, skill, subagent and the rest in one line each.

**4. Go through the steps in order**, Step 0 to Step 9, with the
[walkthrough](docs/WALKTHROUGH.md). Follow "How to do one step" below for each one.

**5. Then do the [exercise](docs/EXERCISE.md)**: a new brief, on your own, with the
[starter kit](starter-kit/README.md).

## The steps

Each step is a **git tag**: a saved snapshot of the repo. Moving between them:

```bash
git tag                          # list the steps
git checkout step-4-checks       # jump to a step
git diff step-3-plan step-4-checks --stat   # see what a step added
git checkout main                # back to the finished version
```

**How to do one step:**
1. `git checkout <tag>`, e.g. `git checkout step-1-spec`.
2. Read that step's section in the [walkthrough on GitHub](https://github.com/saakethkodurigrid/Refund-Triage/blob/main/docs/WALKTHROUGH.md).
   Keep it open in your browser: the copy in your folder is the old one saved with the tag.
3. Start a **new chat** and do the step's **Do**.
4. Run the step's **Check**, if it has one (steps 1–5 and 9 do).
5. Clear your changes before the next step: `git stash` (keeps them aside) or
   `git checkout -- .` (throws them away). Otherwise git silently carries your edits to
   SPEC.md, CLAUDE.md and the rest into the next tag. To keep building on your own work
   instead, use replay mode (below).

When you've done step 9, `git checkout main`.

Things that look scary but are normal:
- Git says **"You are in 'detached HEAD' state"** when you check out a tag. That just means
  you're looking at a snapshot. Nothing is broken.
- **The README and walkthrough in your folder look different at a tag.** Each tag carries the
  docs as they were back then (before `step-9-audit`: no "Start here", no glossary, different
  test counts). That's why step 2 above says to read them on GitHub.
- **Git won't switch because you changed files?** You skipped step 5 above. Run `git stash`,
  then switch. (`git stash pop` brings the changes back.)
- **`git status` shows `?? uv.lock` at steps 0–8.** `uv sync` writes that file, and those tags
  don't list it in `.gitignore` yet (step 9 does). Leave it alone; git carries it across checkouts.
  Claude may suggest committing it: say no. Because of it, `git status` is never clean at those
  tags, so the Stop hook (steps 5–8) always runs its checks. They pass, so Claude still stops.
- **Leftover `__pycache__/` folders** stay behind when you switch tags. Git ignores them and
  they're harmless, but Claude may mention them or mistake them for missing files.
- **Older tags' AGENTS.md says `python scripts/…`.** On a Mac there's often no `python`; use
  `uv run python` (or `python3`) instead.
- **Steps 0–4 have no hooks**, so Claude behaves differently there. That's the point: compare.
- **Steps 0–8 print "1 warning"** after the tests. It's a notice from a library, not part of any
  lesson. Ignore it.

| Tag | Step | What it adds | Read |
|---|---|---|---|
| `step-0-just-prompt` | Just prompt | The one-prompt version: looks done, fails the client's checks | [walkthrough §0](docs/WALKTHROUGH.md#step-0-just-prompt) |
| `step-1-spec` | 1 · Spec | `docs/client-email.md`, `SPEC.md` | [§1](docs/WALKTHROUGH.md#step-1-the-spec) |
| `step-2-notes` | 2 · Notes | `AGENTS.md`, `CLAUDE.md`, folder notes, a path rule | [§2](docs/WALKTHROUGH.md#step-2-notes-for-the-agent) |
| `step-3-plan` | 3 · Plan | `PLAN.md`, `docs/contract.md` | [§3](docs/WALKTHROUGH.md#step-3-plan-first) |
| `step-4-checks` | 4 · Checks | Real code, tests per criterion, `CHECKLIST.md`, `scripts/check_checklist.py` | [§4](docs/WALKTHROUGH.md#step-4-checks) |
| `step-5-guarantees` | 5 · Guarantees | `.claude/settings.json`, four hooks (three scripts + one `cat` command) | [§5](docs/WALKTHROUGH.md#step-5-guarantees) and **[HOOKS.md](docs/HOOKS.md)** |
| `step-6-review` | 6 · Review | `spec-reviewer` subagent, `REVIEW.md`, two fixes | [§6](docs/WALKTHROUGH.md#step-6-fresh-review) |
| `step-7-skills` | 7 · Skills | Three skills in `.claude/skills/` | [§7](docs/WALKTHROUGH.md#step-7-skills) and **[SKILLS.md](docs/SKILLS.md)** |
| `step-8-safe` | 8 · Tidy & safe | `PROGRESS.md`, security rules | [§8](docs/WALKTHROUGH.md#step-8-tidy-and-safe) |
| `step-9-audit` | 9 · Test the tests | Tests that catch real breakages, contract tests, CI, new open questions | [§9](docs/WALKTHROUGH.md#step-9-test-the-tests-for-real) |

## Three ways to use this repo

1. **Read it (20 min).** Walk the tags in order with `git diff`. Read the walkthrough section for each.
2. **Replay it (60–90 min).** Start your own branch from step 0
   (`git switch -c my-replay step-0-just-prompt`) and redo each step yourself with your agent,
   using the prompts in the walkthrough. **Stay on your branch:** skip the `git checkout step-…`
   line at the top of each walkthrough section (it would take you off your branch to the finished
   answer). Instead, compare your files with the tag, e.g. `git diff step-1-spec -- SPEC.md`.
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
tests/               tests per criterion + contract tests (tests/CLAUDE.md: notes for tests)
scripts/             check_checklist.py: the checklist gate
legacy/              old code that's still live. Don't copy it.
.claude/settings.json   deny rules + hook registrations   ← the guarantees
.claude/hooks/          the hook scripts
.claude/rules/          a rule that loads only for app/models.py
.claude/agents/         the spec-reviewer subagent
.claude/skills/         writing-client-specs, running-checks, release
.github/workflows/ci.yml   the same checks on every PR and push to main, whichever agent wrote the code
starter-kit/         templates to copy into your own project
docs/                walkthrough, glossary, hooks guide, skills guide, exercise
```

## Copy this into your own project

See [starter-kit/README.md](starter-kit/README.md). Start with three things: a short `AGENTS.md`,
a `SPEC.md` with numbered criteria, and the Stop hook. Those three remove most "it said done but
it wasn't" moments.

## Using Codex or OpenCode

- Both read `AGENTS.md`. OpenCode also reads `.claude/skills/`. Codex reads skills from
  `.agents/skills/`, so link the folder: `mkdir -p .agents && ln -s ../.claude/skills .agents/skills`.
  (`git status` then shows `?? .agents/` too; leave it. The skills exist from `step-7-skills` on.)
- Two skill features are Claude Code only. `disable-model-invocation: true` doesn't stop Codex
  from using a skill on its own (it lists `release` as usable), and `${CLAUDE_SKILL_DIR}` is
  empty in Codex, so a skill's script commands need the real path, e.g.
  `.claude/skills/writing-client-specs/scripts/check_spec.py`.
- Hooks and `.claude/settings.json` are Claude Code features. With another agent, get the same
  guarantee from a git pre-commit hook or a CI job that runs `uv run pytest -q` and
  `uv run python scripts/check_checklist.py`. This repo's CI job is
  [.github/workflows/ci.yml](.github/workflows/ci.yml). See the last section of [HOOKS.md](docs/HOOKS.md).
