# Glossary

The terms this repo uses, in one or two plain lines. Missing one? It's a gap in the docs: tell your trainer. In order of the steps where you first meet it.

## Working with a coding agent

| Term | Meaning |
|---|---|
| **Coding agent** | An AI that reads your files, runs commands and edits code for you, in a loop, until it thinks the task is done. Claude Code, Codex and OpenCode are coding agents. |
| **Prompt** | What you type to the agent. |
| **Chat / session** | One conversation with the agent. A new chat starts with an empty memory; only the files carry over. |
| **Context** | Everything the agent can "see" right now: your prompts, the files it read, command output. It has a size limit. |
| **Compaction** | When the context gets full, Claude Code summarises the old part to make room. Details said only in chat can be lost. |
| **Slash command** | A command typed in the chat that starts with `/`, such as `/init`, `/hooks`, `/skills`, `/clear`. |
| **Plan mode** | A mode (Shift+Tab in Claude Code) where the agent can read and propose but not change files. |

## Step 1 · Spec

| Term | Meaning |
|---|---|
| **Brief** | What the client sent. Usually short and vague (see `docs/client-email.md`). |
| **Spec (SPEC.md)** | The brief turned into exact, checkable statements. It's the definition of "done". |
| **Acceptance criterion (AC)** | One numbered rule in the spec that a test can pass or fail, e.g. *AC-1: over $500 goes to a person*. |
| **EARS** | A sentence pattern for criteria: `WHEN … the <system> SHALL …`, `IF … THEN the <system> SHALL …` (in this repo, `<system>` is "the API"). It forces a trigger and a result. |
| **Assumption** | A guess you had to make. Written down so the client can confirm or correct it. |
| **Open question** | Something only the client can decide. The agent must not answer it for them. |

## Step 2 · Notes for the agent

| Term | Meaning |
|---|---|
| **AGENTS.md** | A short file of project facts every agent reads: commands, conventions, traps. |
| **CLAUDE.md** | The same idea, for Claude Code. Here it just imports AGENTS.md (`@AGENTS.md`) plus a few Claude-only lines. |
| **Folder notes** | A CLAUDE.md inside a folder (e.g. `tests/CLAUDE.md`). Loads only when the agent works in that folder; the chat then shows `⎿ Loaded tests/CLAUDE.md`. |
| **Path rule** | A file in `.claude/rules/` that loads only when the agent touches matching files. |
| **Model call / gateway / provider SDK** | A *model call* is the code asking an AI model for an answer. A *provider SDK* is a model company's library for making those calls. A *gateway* is the one module all model calls must go through (here `app/gateway.py`), so keys, logging and limits live in one place. |

## Step 3 · Plan

| Term | Meaning |
|---|---|
| **PLAN.md** | The build plan you approved, in small steps. Build one step per chat. |
| **Contract** | The agreed shape of requests and responses (`docs/contract.md`). Other teams rely on it. |

## Step 4 · Checks

| Term | Meaning |
|---|---|
| **Test** | Code that runs your code and checks one exact result. `uv run pytest -q` runs them all. |
| **Red, then green** | Write the test first and watch it fail (red), then write the code that makes it pass (green). |
| **Fake** | A stand-in for a real system (here the Orders API and exchange-rate feed), so tests never touch the real thing. |
| **CHECKLIST.md** | One row per criterion, with **evidence**: the command that was run and its result. |
| **Gate** | A script that says "not done" (exit code 2) while any checklist row is open. |

## Step 5 · Guarantees

| Term | Meaning |
|---|---|
| **Suggestion vs guarantee** | CLAUDE.md is a suggestion: the model reads it and decides. A hook or deny rule is a guarantee: Claude Code enforces it every time. |
| **Hook** | Your own script that Claude Code runs automatically at a fixed moment. See [HOOKS.md](HOOKS.md). |
| **PreToolUse hook** | Runs *before* the agent uses a tool (e.g. edits a file). Can block it. |
| **PostToolUse hook** | Runs *after* a tool call. Used for tidying, e.g. formatting the edited file. |
| **Stop hook** | Runs when the agent tries to say it's finished. Can send it back to work (here: until tests pass and the checklist is done). |
| **SessionStart hook** | Runs when a session starts or is compacted. Here it re-adds key rules after compaction. |
| **Exit code 2** | How a hook says "block". Whatever it prints to stderr is shown to the agent as the reason. |
| **Deny rule** | A line in `.claude/settings.json` (`permissions.deny`) that forbids an action outright, e.g. reading `.env`. |
| **`.claude/settings.json`** | The project's Claude Code settings, shared through git: deny rules and hook registrations. |

## Step 6 · Review

| Term | Meaning |
|---|---|
| **Subagent** | A helper agent with its own, empty context. Defined in `.claude/agents/`. |
| **Fresh-context review** | A subagent reviews the work without having seen the conversation that produced it, so it judges the code, not the story. |

## Step 7 · Skills

| Term | Meaning |
|---|---|
| **Skill** | A folder with a `SKILL.md`: a written procedure the agent loads only when the task matches. See [SKILLS.md](SKILLS.md). |
| **Progressive disclosure** | Only the skill's one-line description is always loaded; the steps, references and scripts load only when needed. |

## Step 8 · Tidy and safe

| Term | Meaning |
|---|---|
| **PROGRESS.md** | Hand-over notes between chats: what was done, decided, and what's next. |
| **`.env`** | A file of secrets (URLs, keys). Never committed, never read by the agent. `.env.example` shows its shape. |
| **Sandbox endpoint** | A test copy of a real system, safe to call. Never point an agent at production. |
| **Prompt injection** | Instructions hidden in data (a ticket, a web page) that try to steer the agent. Treat such text as data. |

## Step 9 · Test the tests

| Term | Meaning |
|---|---|
| **Mutation testing** | Break the code on purpose and check a test fails. If none fails, the tests weren't checking that. |
| **CI** | Continuous integration: a server (here GitHub Actions) runs the same checks on every pull request and every push to `main`. |
| **Required check** | A CI job that branch protection says must pass before a pull request can merge. |

## Tools and code words

| Term | Meaning |
|---|---|
| **git tag** | A named snapshot of the repo. Each step here is one (`git checkout step-4-checks`). |
| **uv** | A tool that installs a Python project's dependencies and runs its commands (`uv sync`, `uv run …`). |
| **uv.lock** | The exact package versions `uv sync` installed, written by uv. Leave it alone in this repo. |
| **pytest / mypy / ruff** | Python's test runner / type checker / linter and formatter. |
| **FastAPI** | The Python web framework the service is written in. You don't need to know it for the lessons. |
| **p95** | 95th-percentile response time: 95% of requests are at least this fast. |
| **400 / 404 / 422 / 500** | HTTP status codes: bad request / not found / invalid input / server error. |
| **FX / FX feed** | FX = foreign exchange (currency conversion). The FX feed is Finance's daily list of exchange rates; `app/fx.py` reads it. |
| **Reason code** | The short label the API returns with a decision, e.g. `OVER_LIMIT` or `FLAGGED_ACCOUNT`, so people can see *why*. |
| **Edge case** | An input at or just past a limit (exactly $500, an empty order_id) where bugs like to hide. |
| **Staging** | A copy of production used for testing before release. |
| **monkeypatch** | A pytest helper that swaps out a function or value for one test only, e.g. to replace the real Orders client with a fake. |
| **Regex** | Regular expression: a small pattern language for matching text. `Edit\|Write` means "Edit or Write". |
| **stdin / stdout / stderr** | A program's three standard streams: input it reads, normal output, and error output. Hooks read JSON on stdin and give reasons on stderr. |
| **Symlink** | A file that points to another file, like a shortcut. |
| **Frontmatter** | The block between `---` lines at the top of a Markdown file, holding settings such as a skill's `name` and `description`. |
| **FDE** | Forward-deployed engineer: an engineer who works directly with a client's team on their problem. |
| **Grid Dynamics** | The company that runs this FDE session. Its approved-tools rules apply alongside the client's. |
| **SDLC** | Software development life cycle: spec, plan, build, test, review, release. |
| **Triage** | Sorting incoming items by what should happen next. Here: approve a refund automatically, or send it to a person. |
| **API / endpoint** | An API is a way for programs to talk to a service. An endpoint is one address in it, e.g. `POST /triage` or `GET /health` (which just answers "I'm up"). |
| **JSON** | The text format programs use to send data, e.g. `{"order_id": "A1", "amount": 620}`. Hooks receive one JSON object, the *payload*, describing the tool call. |
| **Contract tests** | Tests that check the requests and responses still match `docs/contract.md`. |
| **Environment variable (env var)** | A named setting the shell passes to programs, e.g. `ORDERS_API_URL`. `.env` holds them for this project. |
| **`.venv/`** | The folder where `uv sync` installs this project's Python packages. Never edit it; delete it and rerun `uv sync` if it breaks. |
| **Exit code / `$?`** | Every command ends with a number: 0 = success, anything else = a problem. `echo $?` prints the last one. |
| **`-q`** | "Quiet": a flag that makes a command print less, e.g. `pytest -q`. |
| **cwd** | Current working directory: the folder a command runs in. |
| **`chmod +x`** | Marks a file as a program you're allowed to run. |
| **Redis** | A popular database server. In step 3 it's an example of something the agent added that nobody asked for. |
| **Runbook** | Step-by-step instructions for an operational task, e.g. a release. |
| **Cursor** | Another AI code editor that reads AGENTS.md. |

## Claude Code words

| Term | Meaning |
|---|---|
| **Tool / tool name** | An action the agent can take. Claude Code's tools have names such as `Read`, `Edit`, `Write`, `MultiEdit` (several edits to one file) and `Bash` (run a shell command). Hooks match on these names. |
| **Matcher** | The part of a hook's settings that says which tools it applies to, e.g. `"matcher": "Edit\|Write\|MultiEdit"`. It's a regex. |
| **`$CLAUDE_PROJECT_DIR`** | A variable Claude Code sets to your project's folder, so a hook command finds its script whatever folder Claude is in. |
| **`/context`** | Shows what's in the context right now. Its *Memory files* entry counts the CLAUDE.md and AGENTS.md files loaded at the start. |
| **Fork (a session)** | Start a new session that copies an existing one's conversation so far, then goes its own way. `SessionStart` hooks can match it with `fork`. |
| **Memory files** | Claude Code's name for the instruction files it loads automatically: CLAUDE.md files and what they import. |
| **`/code-review`** | A built-in command that reviews your current changes for bugs. |
| **`/sandbox`** | Turns on Claude Code's sandbox, which limits what files and network the agent's shell commands can reach. |
| **MCP / `/mcp`** | Model Context Protocol: a standard way to plug outside tools and data (a database, a ticket system) into an agent. `/mcp` lists the ones connected. |
| **Plugin** | A bundle of skills, hooks, subagents and commands you can install into Claude Code in one go. |
| **`/init`** | Asks Claude to read the repo and draft a CLAUDE.md. You then cut it down (step 2). |
| **`${CLAUDE_SKILL_DIR}`** | A variable Claude Code sets to the skill's own folder, so a skill can run its scripts from anywhere. |
| **Agent Skills format** | The open folder layout for skills (`SKILL.md` plus optional `references/` and `scripts/`) that several coding agents understand. |

## Git words

| Term | Meaning |
|---|---|
| **Commit** | A saved snapshot of your changes, with a message: `git add -A && git commit -m "…"`. |
| **HEAD** | Git's name for "where you are now": the commit or tag you have checked out. |
| **`A...B` (three dots)** | In `git diff A...B`: the changes made on B since it split off from A. `git diff step-5-guarantees...HEAD` = what changed since step 5. |
| **Branch** | A named line of work. `git switch -c my-branch` creates one and moves you onto it. A tag is a fixed snapshot; a branch moves as you commit. |
| **Pull request (PR)** | A request, on GitHub, to merge your branch into `main`. Others review it and CI runs on it first. |
| **Branch protection** | A GitHub setting that stops changes reaching `main` unless, for example, CI passes and someone approved. |
| **Force-push** | `git push --force`: overwrites the shared history on the server. It can destroy other people's work, so this repo denies it. `--force-with-lease` is a safer form (it refuses if someone else pushed in the meantime), but this repo's deny rule blocks it too. |
| **`.gitignore` / gitignored** | A file listing paths git should ignore. A *gitignored* file never shows in `git status` and is never committed, e.g. `.env`. |
| **`??` in `git status`** | `git status --short` marks a file git has never been told about (untracked) with `??`, and a changed file with `M`. |
| **Git pre-commit hook** | A script *git* runs before each commit. Not the same thing as a Claude Code hook, which Claude Code runs around the agent's actions. |
